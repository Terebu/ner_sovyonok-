"""Launch only the isolated game, which captures its own renderer to FFmpeg."""
from pathlib import Path
import json
import os
import subprocess
import sys
import shutil

ROOT = Path(__file__).resolve().parents[1]

def main():
    env_info = json.loads((ROOT/'reports'/'environment.json').read_text(encoding='utf-8'))
    sandbox = Path(env_info['sandbox'])
    if sandbox.resolve() == ROOT.parent.parents[2].resolve() or ROOT.parent.parents[2].resolve() in sandbox.resolve().parents:
        raise RuntimeError('Refusing to launch the original game')
    out = ROOT/'captures'
    out.mkdir(exist_ok=True)
    if (out/'crash.txt').exists():
        shutil.move(str(out/'crash.txt'),str(ROOT/'reports'/'previous_capture_error.log'))
    env = dict(os.environ, NS_SHOWCASE='1', NS_SHOWCASE_OUT=str(out),
               NS_SHOWCASE_FFMPEG=env_info['ffmpeg'], SDL_AUDIODRIVER='dummy',
               RENPY_RENDERER='gl2', RENPY_SKIP_SPLASHSCREEN='')
    if '--relationships-only' in sys.argv:
        env['NS_SHOWCASE_STAGE']='relationships'
    # No screen/desktop capture: pixels originate inside this private engine copy.
    proc = subprocess.Popen([env_info['renpy_python'], str(sandbox/'Everlasting Summer.py'), str(sandbox)],
                            cwd=sandbox, env=env)
    (ROOT/'reports'/'capture_process.json').write_text(json.dumps(dict(pid=proc.pid)), encoding='utf-8')
    print('Isolated capture PID:', proc.pid, flush=True)
    try:
        code = proc.wait(timeout=600)
    except subprocess.TimeoutExpired:
        proc.terminate()
        raise RuntimeError('Capture timed out; inspect the isolated traceback.txt and captures/crash.txt')
    print('Capture exit:', code)
    if code:
        raise SystemExit(code)
    report = json.loads((out/'capture_report.json').read_text(encoding='utf-8'))
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
