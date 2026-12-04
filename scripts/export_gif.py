#!/usr/bin/env python3
"""Offline GIF export from a local video; no downloads, no overwrites."""
import argparse, json, shutil, subprocess, sys, tempfile
from pathlib import Path

def main():
    p=argparse.ArgumentParser();p.add_argument('video',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--fps',type=int,default=12);p.add_argument('--width',type=int,default=640);p.add_argument('--seconds',type=float);p.add_argument('--loop',type=int,default=0,help='0 infinite; -1 no loop');a=p.parse_args()
    if not a.video.is_file() or a.out.suffix.lower()!='.gif' or a.out.exists():sys.exit('Require existing local input, new .gif output.')
    if not 1<=a.fps<=30 or not 16<=a.width<=1920 or (a.seconds is not None and not 0<a.seconds<=600) or not -1<=a.loop<=65535:sys.exit('Invalid export options.')
    ff=shutil.which('ffmpeg');fp=shutil.which('ffprobe')
    if not ff or not fp:sys.exit('Local ffmpeg and ffprobe required; no install attempted.')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.out.parent) as d:
        tmp=Path(d)/'result.gif'
        # Restrict input protocols to local file/pipe. No external media references.
        cmd=[ff,'-hide_banner','-loglevel','error','-nostdin','-protocol_whitelist','file,pipe','-i',str(a.video.resolve())]
        if a.seconds is not None:cmd+=['-t',str(a.seconds)]
        cmd+=['-filter_complex_threads','1','-filter_complex',f'[0:v]fps={a.fps},scale={a.width}:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer','-an','-loop',str(a.loop),str(tmp)]
        subprocess.run(cmd,check=True)
        meta=json.loads(subprocess.check_output([fp,'-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=codec_name,width,height,nb_read_frames:format=duration','-of','json',str(tmp)],text=True))
        if not meta.get('streams') or meta['streams'][0]['codec_name']!='gif' or int(meta['streams'][0]['nb_read_frames'])<2:sys.exit('GIF validation failed.')
        subprocess.run([ff,'-v','error','-nostdin','-i',str(tmp),'-f','null','-'],check=True)
        tmp.rename(a.out)
    print(json.dumps({'output':str(a.out),'bytes':a.out.stat().st_size,'metadata':meta,'audio':False,'loop':a.loop},indent=2))
if __name__=='__main__':main()
