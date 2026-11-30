"""Install teaser_capture.rpy into the isolated sandbox and record real scenes (1920x1080)."""
import json, os, shutil, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[1]
env = json.loads((R/'reports'/'environment.json').read_text(encoding='utf-8'))
sb = Path(env['sandbox'])
shutil.copy(R/'scripts'/'teaser_capture.rpy.txt', sb/'game'/'teaser_capture.rpy')
out = R/'captures_teaser'; out.mkdir(exist_ok=True)
e = dict(os.environ, NS_SHOWCASE='1', NS_TEASER='1', NS_SHOWCASE_OUT=str(out),
         NS_SHOWCASE_FFMPEG=env['ffmpeg'], SDL_AUDIODRIVER='dummy', RENPY_RENDERER='gl2')
print('exit', subprocess.Popen([env['renpy_python'], str(sb/'Everlasting Summer.py'), str(sb)], cwd=sb, env=e).wait(timeout=600))
