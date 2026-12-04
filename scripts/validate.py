#!/usr/bin/env python3
"""Conservative static checks, not a security proof."""
import argparse,json,re,sys
from pathlib import Path
from html.parser import HTMLParser
class Scan(HTMLParser):
    def __init__(self): super().__init__(); self.issues=[]
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if k in ('src','href','poster','action','data','srcset','formaction') and v and re.search(r'(?i)(?:https?:|//|wss?:|ftp:)',v): self.issues.append(f'{tag}.{k}: external reference')
        if tag in ('iframe','object','embed'): self.issues.append(f'{tag}: embedded content not permitted')
    handle_startendtag=handle_starttag

def check(html,spec=None):
    s=html.read_text(); p=Scan();p.feed(s); problems=p.issues
    for pat in [r'(?i)\b(?:fetch|XMLHttpRequest|WebSocket|EventSource|sendBeacon|importScripts)\s*\(',r'(?i)\bimport\s*\(',r'(?i)@import\b',r'(?i)url\s*\(\s*[\'\"]?\s*(?:https?:|//)',r'\bMath\.random\s*\(']:
        if re.search(pat,s): problems.append('disallowed or nondeterministic pattern: '+pat)
    for token in ['renderFrame','getAnimationMeta','id="stage"']:
        if token not in s: problems.append('missing capture contract: '+token)
    if spec:
        d=json.loads(spec.read_text());end=0;ids=set()
        for k in ['width','height','fps','frames']:
            if type(d.get(k)) is not int or d[k]<=0:problems.append('invalid '+k)
        for a in d.get('scenes',[]):
            if a.get('id') in ids:problems.append('duplicate scene ID')
            ids.add(a.get('id'))
            if type(a.get('start')) is not int or type(a.get('end')) is not int or a['start']!=end or a['end']<=a['start']:problems.append('invalid or noncontiguous scene: '+str(a.get('id')))
            end=a.get('end',end)
        if end!=d.get('frames'):problems.append('scene coverage != frame count')
    return problems
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('html',type=Path);p.add_argument('--spec',type=Path);a=p.parse_args()
    issues=check(a.html,a.spec);print(json.dumps({'status':'FAIL' if issues else 'PASS','issues':issues,'scope':'static patterns and optional scene continuity only'},indent=2));sys.exit(bool(issues))
