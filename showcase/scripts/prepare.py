"""Inventory the source and prepare an isolated, writable game copy. Python 3.10+."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import importlib.util

HERE = Path(__file__).resolve().parent
SHOWCASE = HERE.parent
MOD = SHOWCASE.parent
GAME = MOD.parents[1]
BASE = GAME.parent
SANDBOX = Path(os.environ.get('NS_SHOWCASE_SANDBOX', 'D:/NieR_Sovyonok_Technical_Showcase'))

def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''):
            h.update(b)
    return h.hexdigest()

def inventory():
    files = []
    scripts = {}
    for p in sorted(MOD.rglob('*')):
        if not p.is_file() or SHOWCASE in p.parents:
            continue
        rel = p.relative_to(MOD).as_posix()
        files.append(dict(path=rel, bytes=p.stat().st_size, sha256=digest(p)))
        if p.suffix == '.rpy':
            s = p.read_text(encoding='utf-8-sig')
            scripts[rel] = dict(lines=len(s.splitlines()), definitions=[
                dict(line=n, code=l.strip()) for n, l in enumerate(s.splitlines(), 1)
                if re.match(r'^(screen |label |transform |image |define |default |    def |    class )', l)])
    (SHOWCASE/'reports').mkdir(exist_ok=True, parents=True)
    (SHOWCASE/'reports'/'source_manifest.json').write_text(json.dumps(files, ensure_ascii=False, indent=2), encoding='utf-8')
    (SHOWCASE/'reports'/'code_inventory.json').write_text(json.dumps(scripts, ensure_ascii=False, indent=2), encoding='utf-8')
    return files

def prepare():
    if SANDBOX.resolve() == BASE.resolve() or BASE.resolve() in SANDBOX.resolve().parents:
        raise RuntimeError('Sandbox must be outside the original game')
    manifest = inventory()
    SANDBOX.mkdir(exist_ok=True)
    # All runtime and engine files are copied, never hardlinked or edited in place.
    for dirname in ('renpy', 'lib'):
        shutil.copytree(BASE/dirname, SANDBOX/dirname, dirs_exist_ok=True)
    shutil.copy2(BASE/'Everlasting Summer.py', SANDBOX/'Everlasting Summer.py')
    isolated_game = SANDBOX/'game'
    isolated_game.mkdir(exist_ok=True)
    for p in GAME.iterdir():
        if p.name in ('mods', 'saves', 'cache'):
            continue
        if p.is_dir():
            shutil.copytree(p, isolated_game/p.name, dirs_exist_ok=True)
        else:
            shutil.copy2(p, isolated_game/p.name)
    isolated_mod = isolated_game/'mods'/MOD.name
    for item in manifest:
        p = MOD/item['path']
        dest = isolated_mod/item['path']
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dest)
    # A .rpy template is deliberately kept as .txt in the installed original game.
    shutil.copy2(HERE/'technical_showcase.rpy.txt', isolated_game/'technical_showcase.rpy')
    (SANDBOX/'private_saves').mkdir(exist_ok=True)
    import imageio_ffmpeg
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    info = dict(source=str(MOD), sandbox=str(SANDBOX), python=sys.executable,
                renpy_python=str(SANDBOX/'lib'/'windows-x86_64'/'python.exe'),
                sdk='D:/renpy/renpy-8.4.1-sdk', ffmpeg=ffmpeg,
                capture='RenPy screenshot_to_bytes -> PNG pipe -> FFmpeg, no desktop recording',
                packages={m: bool(importlib.util.find_spec(m)) for m in ('PIL','numpy','cv2','imageio_ffmpeg','mss')})
    (SHOWCASE/'reports'/'environment.json').write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(info, ensure_ascii=False, indent=2))

def verify():
    files = json.loads((SHOWCASE/'reports'/'source_manifest.json').read_text(encoding='utf-8'))
    changed = [v['path'] for v in files if not (MOD/v['path']).is_file() or digest(MOD/v['path']) != v['sha256']]
    result = dict(verified_files=len(files), changed=changed, ok=not changed)
    (SHOWCASE/'reports'/'source_integrity.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))
    if changed:
        raise SystemExit(1)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    verify() if args.verify else prepare()
