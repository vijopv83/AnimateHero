#!/usr/bin/env python3
"""Original offline Pillow GIF primitives, no intermediate video or external services."""
import argparse, json, math, tempfile, os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

PRESETS=('feature','walkthrough','workflow','logo','infographic','loading','isometric')
BG='#101d30'; PANEL='#1d3048'; WHITE='#f3f7ff'; MUTED='#bac9da'; ACCENT='#5ddbc5'
def make(spec, t):
    w,h=640,360
    im=Image.new('RGB',(w,h),BG); d=ImageDraw.Draw(im)
    font=ImageFont.load_default(size=18); small=ImageFont.load_default(size=13); big=ImageFont.load_default(size=33)
    def txt(x,y,s,f=font,c=WHITE,anchor='la'):
        d.text((x,y),str(s),font=f,fill=c,anchor=anchor)
    def box(x,y,X,Y,fill=PANEL,outline=None): d.rounded_rectangle((x,y,X,Y),radius=12,fill=fill,outline=outline,width=2)
    def arrow(x,y,X,Y,c=MUTED):
        d.line((x,y,X,Y),fill=c,width=3); a=math.atan2(Y-y,X-x);d.polygon([(X,Y),(X-9*math.cos(a-.5),Y-9*math.sin(a-.5)),(X-9*math.cos(a+.5),Y-9*math.sin(a+.5))],fill=c)
    def ease(x): x=max(0,min(1,x));return x*x*(3-2*x)
    mode=spec['preset']; title=spec['title']; labels=spec.get('labels',[]); p=ease(t*1.4); stage=min(len(labels)-1,int(t*len(labels))) if labels else 0
    txt(32,26,title,big);d.line((32,73,608,73),fill=PANEL,width=2)
    if mode in ('workflow','feature'):
        n=len(labels); width=(576-(n-1)*20)/n
        for i,l in enumerate(labels):
            x=32+i*(width+20); active=i<=stage;box(x,132,x+width,230,PANEL,ACCENT if active else '#40546c');txt(x+width/2,152,f'{i+1:02}',small,ACCENT if active else MUTED,'ma');txt(x+width/2,190,l,font,WHITE,'mm');
            if i<n-1:arrow(x+width+2,181,x+width+18,181,ACCENT if i<stage else MUTED)
        txt(320,272,labels[stage],big,ACCENT,'mm')
    elif mode=='walkthrough':
        box(32,96,608,294);box(44,108,176,282,'#14243a');txt(56,123,'DEMO',small,ACCENT)
        for i,l in enumerate(labels):
            y=157+i*36
            if i==stage:box(50,y-8,169,y+22,'#36536a')
            txt(58,y,l,small)
        txt(200,126,labels[stage],big);box(200,181,583,260,'#253e56');txt(216,202,'Illustrative screen',font);txt(216,232,f'Step {stage+1} of {len(labels)}',small,MUTED)
    elif mode=='logo':
        # Original text wordmark, not a reproduction of an official logo.
        txt(320,188+int(20*(1-p)),spec['wordmark'],big,ACCENT,'mm');d.line((320-160*p,225,320+160*p,225),fill=ACCENT,width=4)
        txt(320,260,'Text wordmark concept',small,MUTED,'mm')
    elif mode=='infographic':
        values=spec['values']; scale=max(values) or 1; n=len(values)
        for i,(l,v) in enumerate(zip(labels,values)):
            y=106+i*55;txt(32,y+5,l,small);box(170,y,520,y+24,'#263c55'); ww=350*v/scale*p
            if ww>0:d.rounded_rectangle((170,y,170+ww,y+24),radius=5,fill=ACCENT)
            txt(605,y+12,f'{v:g}',font,WHITE,'rm')
    elif mode=='loading':
        for i in range(12):
            a=2*math.pi*i/12; j=(i-int(t*12))%12; v=1-j/14; color=tuple(int(a*v+b*(1-v)) for a,b in zip((93,219,197),(29,48,72)));x=320+58*math.cos(a);y=181+58*math.sin(a);d.ellipse((x-8,y-8,x+8,y+8),fill=color)
        txt(320,270,labels[0] if labels else 'Loading',font,MUTED,'mm')
    elif mode=='isometric':
        # Axonometric 2D projection; not a 3D renderer.
        for i in range(3):
            x=320+int((i-1)*110*p);y=168+i*5;d.polygon([(x,y-42),(x+57,y-15),(x,y+12),(x-57,y-15)],fill=ACCENT);d.polygon([(x-57,y-15),(x,y+12),(x,y+66),(x-57,y+39)],fill='#286d71');d.polygon([(x,y+12),(x+57,y-15),(x+57,y+39),(x,y+66)],fill='#3c9b99')
        txt(320,275,'Isometric projection (2D)',font,MUTED,'mm')
    txt(32,326,spec.get('footer','Illustrative animation'),small,MUTED)
    if mode!='loading':d.line((32,350,32+576*t,350),fill=ACCENT,width=3)
    return im

def validate(s):
    if s.get('preset') not in PRESETS:raise ValueError('Unknown preset')
    if not isinstance(s.get('title'),str) or not 1<=len(s['title'])<=34:raise ValueError('Title: 1–34 characters')
    labels=s.get('labels',[])
    if not isinstance(labels,list) or any(not isinstance(x,str) or not 1<=len(x)<=14 for x in labels):raise ValueError('Labels: strings of 1–14 characters')
    if s['preset'] in ('feature','workflow','walkthrough','infographic') and not 2<=len(labels)<=3:raise ValueError('Use 2–3 labels')
    if s['preset']=='logo' and (not isinstance(s.get('wordmark'),str) or not 1<=len(s['wordmark'])<=24):raise ValueError('Wordmark: 1–24 characters')
    if s['preset']=='infographic':
        v=s.get('values',[])
        if len(v)!=len(labels) or any(type(x) not in (int,float) or not math.isfinite(x) or not 0<=x<=1e9 for x in v):raise ValueError('Supply matching nonnegative finite values')
    if not isinstance(s.get('footer',''),str) or len(s.get('footer',''))>75:raise ValueError('Footer: at most 75 characters')

def main():
    p=argparse.ArgumentParser();p.add_argument('spec',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=float,default=4);p.add_argument('--fps',type=int,choices=(5,10,20,25),default=10);p.add_argument('--loop',type=int,default=0,help='0 infinite, -1 once');p.add_argument('--max-kb',type=int,default=5000);a=p.parse_args()
    if a.out.exists() or a.out.suffix.lower()!='.gif' or not 0.4<=a.seconds<=15 or not -1<=a.loop<=65535 or a.max_kb<1: p.error('Invalid options or existing output')
    s=json.loads(a.spec.read_text());validate(s);n=round(a.seconds*a.fps);delay=1000//a.fps
    if n<2 or n>300:p.error('Require 2–300 frames')
    if make(s,0).tobytes()!=make(s,0).tobytes():raise ValueError('Non-deterministic renderer')
    frames=[make(s,i/n if s['preset']=='loading' else i/(n-1)).quantize(colors=96) for i in range(n)]
    a.out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.out.parent) as tmp:
        dest=Path(tmp)/'result.gif';opts={} if a.loop==-1 else {'loop':a.loop}
        frames[0].save(dest,save_all=True,append_images=frames[1:],duration=delay,disposal=2,optimize=True,**opts)
        with Image.open(dest) as im:
            count=im.n_frames;duration=0;first=im.convert('RGB').tobytes();different=False
            for i in range(count):im.seek(i);im.load();duration+=im.info.get('duration',0);different|=im.convert('RGB').tobytes()!=first
            if count<2 or not different or duration!=n*delay or im.size!=(640,360):raise ValueError('GIF decode/motion/duration validation failed')
        if dest.stat().st_size>a.max_kb*1024:raise ValueError('File exceeds size budget; reduce duration or fps')
        if a.out.exists():raise FileExistsError(a.out)
        os.link(dest,a.out)
    print(json.dumps({'output':str(a.out),'preset':s['preset'],'requested_frames':n,'encoded_frames':count,'duration_ms':duration,'bytes':a.out.stat().st_size,'size':[640,360],'loop':a.loop,'audio':False}))
if __name__=='__main__':main()
