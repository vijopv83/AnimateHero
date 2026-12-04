#!/usr/bin/env python3
"""Discover local prerequisites without network, installation or launching renderers."""
import argparse, importlib.util, json, shutil, sys
from pathlib import Path

def module(name):
    try: return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError): return False

def main():
    p=argparse.ArgumentParser();p.add_argument('--project',type=Path,default=Path.cwd());a=p.parse_args()
    cli={n:shutil.which(n) for n in ['ffmpeg','ffprobe','chromium','google-chrome','node','blender','manim','latex']}
    mods={n:module(n) for n in ['PIL','playwright','manim']}
    local={n:(a.project/'node_modules'/n/'package.json').is_file() for n in ['remotion','@remotion/cli','three','playwright']}
    print(json.dumps({'python':sys.version.split()[0],'executables':cli,'python_modules':mods,'project_node_packages':local,'candidate_routes':{'html':True,'mp4':bool(mods['playwright'] and (cli['chromium'] or cli['google-chrome']) and cli['ffmpeg']),'gif_from_mp4':bool(cli['ffmpeg'] and cli['ffprobe']),'manim':bool(cli['manim'] or mods['manim']),'blender':bool(cli['blender']),'remotion':bool(cli['node'] and local['remotion'] and local['@remotion/cli']),'threejs':local['three']},'status':'Discovery only; actual engine smoke test required.'},indent=2))
if __name__=='__main__':main()
