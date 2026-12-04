#!/usr/bin/env python3
"""Local-only HTML frame capture. No downloads or dependency installation."""
import argparse,base64,io,json,shutil,subprocess,sys
from pathlib import Path
from urllib.parse import urlparse

def main():
    p=argparse.ArgumentParser();p.add_argument('html',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--chromium');p.add_argument('--contact',action='store_true');p.add_argument('--audio',type=Path);p.add_argument('--max-frames',type=int);a=p.parse_args()
    try:from playwright.sync_api import sync_playwright
    except ImportError:sys.exit('Missing local Playwright; HTML remains usable. No install attempted.')
    chromium=a.chromium or shutil.which('chromium') or shutil.which('google-chrome');ffmpeg=shutil.which('ffmpeg')
    if not chromium or not ffmpeg:sys.exit('Missing local Chromium or ffmpeg; no install attempted.')
    if a.contact:
        try:from PIL import Image,ImageDraw
        except ImportError:sys.exit('Contact sheet needs existing local Pillow.')
    from validate import check
    if check(a.html):sys.exit('Static validation failed; run validate.py for details.')
    a.out.parent.mkdir(parents=True,exist_ok=True);tmp=a.out.with_name(a.out.stem+'.partial.mp4');blocked=[];errors=[];samples=[];proc=None
    if a.out.exists() or tmp.exists():sys.exit('Refusing to overwrite existing output or partial file.')
    if a.audio and not a.audio.is_file():sys.exit('Local audio file missing.')
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(executable_path=chromium,headless=True,args=['--disable-background-networking','--disable-component-update','--disable-sync','--no-first-run'])
            context=browser.new_context(viewport={'width':1280,'height':720},device_scale_factor=1,service_workers='block',reduced_motion='reduce')
            def route(r):
                u=urlparse(r.request.url)
                if u.scheme in ('data','blob','about'):r.continue_()
                else:blocked.append(r.request.url);r.abort()
            context.route('**/*',route);page=context.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(a.html.read_text(encoding='utf-8'),wait_until='load');m=page.evaluate('getAnimationMeta()');w,h,fps,n=(m[k] for k in ('width','height','fps','frames'))
            if any(type(i) is not int or i<=0 for i in (w,h,fps,n)) or w%2 or h%2:raise ValueError('Invalid metadata; dimensions must be even positive integers.')
            if a.max_frames is not None:
                if a.max_frames<=0:raise ValueError('max-frames must be positive')
                n=min(n,a.max_frames)
            page.set_viewport_size({'width':w,'height':h});page.evaluate('typeof prepareExport === "function" && prepareExport()');stage=page.locator('#stage');b=stage.bounding_box()
            if not b or round(b['width'])!=w or round(b['height'])!=h:raise ValueError('Stage size differs from metadata')
            def frame(i):
                page.evaluate('(i)=>renderFrame(i)',i)
                if stage.evaluate('(el)=>el instanceof HTMLCanvasElement'):
                    return base64.b64decode(stage.evaluate('(el)=>el.toDataURL("image/png").split(",")[1]'))
                return stage.screenshot(animations='disabled',timeout=10000)
            first=frame(0);frame(n-1);again=frame(0)
            if first!=again:raise ValueError('Frame 0 differs after seeking')
            cmd=[ffmpeg,'-hide_banner','-loglevel','error','-n','-f','image2pipe','-framerate',str(fps),'-vcodec','png','-i','-']
            if a.audio:cmd+=['-i',str(a.audio.resolve()),'-map','0:v:0','-map','1:a:0','-c:a','aac','-af','apad','-shortest']
            cmd+=['-c:v','libx264','-threads','2','-pix_fmt','yuv420p','-movflags','+faststart','-t',str(n/fps),str(tmp)]
            proc=subprocess.Popen(cmd,stdin=subprocess.PIPE);indices=set(round(i*(n-1)/8) for i in range(9))
            for i in range(n):
                data=frame(i);proc.stdin.write(data)
                if a.contact and i in indices:samples.append((i,data))
                if blocked or errors:raise RuntimeError(f'Blocked requests={blocked}; page errors={errors}')
            proc.stdin.close();rc=proc.wait();proc=None
            if rc:raise RuntimeError(f'ffmpeg failed: {rc}')
            browser.close()
        if a.contact:
            sheet=Image.new('RGB',(960,3*204),'white');draw=ImageDraw.Draw(sheet)
            for j,(i,data) in enumerate(samples):
                im=Image.open(io.BytesIO(data)).convert('RGB');im.thumbnail((320,180));x=(j%3)*320;y=(j//3)*204;sheet.paste(im,(x,y));draw.text((x+8,y+182),f'Frame {i} | {i/fps:.2f}s',fill='black')
            sheet.save(a.out.with_name(a.out.stem+'-contact.png'))
        tmp.rename(a.out);print(json.dumps({'output':str(a.out),'frames':n,'fps':fps,'width':w,'height':h,'duration':n/fps,'frame0_seek_equal':True,'blocked_requests':blocked,'page_errors':errors,'diagnostic_limit':a.max_frames},indent=2))
    finally:
        if proc is not None:
            if proc.stdin and not proc.stdin.closed:proc.stdin.close()
            proc.kill();proc.wait()
        if tmp.exists():tmp.unlink()
if __name__=='__main__':main()
