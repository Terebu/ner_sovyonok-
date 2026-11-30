"""Run retained QA sources in the installed Ren'Py; no test RPY remains active afterwards."""
from pathlib import Path
import argparse,json,os,shutil,subprocess,sys,tempfile,time,uuid

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--case',required=True,choices=('audio','audio-state','staging','cg','cleanup','platform','routes','menu'))
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    root=Path(__file__).resolve().parent.parent
    game=root.parent.parent.parent
    output=(args.output or Path(tempfile.gettempdir())/('asnam-'+args.case+'-'+uuid.uuid4().hex)).resolve()
    if output.exists():raise RuntimeError('Use a new output directory')
    output.mkdir(parents=True)
    cases={
      'audio':('audio_api/refactor_b_audio_qa.rpy.source','', 'architecture_audio_result'),
      'audio-state':('refactor/audio_state.rpy.source','ns_refactor_audio_state','audio_state'),
      'staging':('refactor/staging.rpy.source','ns_refactor_staging','staging'),
      'cg':('refactor/cg.rpy.source','ns_refactor_cg','cg'),
      'cleanup':('refactor/cleanup.rpy.source','ns_refactor_cleanup','rc4_result'),
      'platform':('refactor/platform.rpy.source','ns_refactor_platform','platform'),
      'routes':(None,'ns_rc4_qa','rc4_result'),
      'menu':('refactor/menu.rpy.source','ns_refactor_menu','menu')}
    source,label,report=cases[args.case]
    pairs=[('refactor/common.rpy.source','ns_refactor_common_temp.rpy'),('refactor/routes.rpy.source','ns_refactor_routes_temp.rpy')]
    if source:pairs.append((source,'ns_refactor_case_temp.rpy'))
    targets=[];recorder=None
    env=os.environ.copy()
    for key in ('NS_AUDIO_API_QA','NS_AUDIO_MISC_QA','NS_REFACTOR_CASE','NS_RC4_QA','NS_SELFTEST'):
        env.pop(key,None)
    env.pop('PYTHONPATH',None)  # Keep Python 3 test dependencies out of RenPy's Python 2.
    env.update(NS_LAUNCH_SMOKE=str(output),RENPY_PERFORMANCE_TEST='0')
    if args.case=='platform':env['RENPY_VARIANT']='touch pc'
    if label:env['NS_REFACTOR_CASE']=label
    else:env['NS_AUDIO_API_QA']='1'
    try:
        for src,dst in pairs:
            target=root/'tests'/dst
            if target.exists() or target.with_suffix('.rpyc').exists():raise RuntimeError('Reserved temporary test already exists: '+str(target))
            shutil.copy2(root/'tests'/src,target);targets.append(target)
        if args.case=='audio':
            import soundcard,numpy
            recorder=subprocess.Popen([sys.executable,str(root/'tests/audio_api/loopback.py'),str(output)],stdout=(output/'recorder.log').open('w'),stderr=(output/'recorder.err').open('w'),creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
            deadline=time.monotonic()+20
            while not (output/'recorder_ready').exists():
                if recorder.poll() is not None or time.monotonic()>deadline:raise RuntimeError('WASAPI recorder failed; inspect recorder.err')
                time.sleep(.1)
        with (output/'engine.log').open('w',encoding='utf-8') as log:
            result=subprocess.run([str(game/'lib/windows-x86_64/python.exe'),str(game/'Everlasting Summer.py'),'.'],cwd=game,env=env,stdout=log,stderr=subprocess.STDOUT,timeout=600)
        if result.returncode:raise RuntimeError('RenPy failed: '+str(output))
        data=json.loads((output/(report+'.json')).read_text(encoding='utf-8'))
        if data.get('ok') is not True:raise RuntimeError('QA reported failure: '+str(output))
        if args.case=='cg':
            from PIL import Image,ImageChops
            diff=ImageChops.difference(Image.open(output/'original_high.png'),Image.open(output/'refactored_high.png'))
            if diff.getbbox():raise RuntimeError('High differs from the original renderer')
        if args.case=='staging':
            from PIL import Image,ImageStat
            frames=list(output.glob('fade_*.bmp'))
            if not frames or min(sum(ImageStat.Stat(Image.open(p).convert('RGB')).mean)/3 for p in frames)>1:raise RuntimeError('No black fade frame captured')
        print(json.dumps(dict(ok=True,case=args.case,output=str(output),report=data),ensure_ascii=False))
    finally:
        if recorder:
            (output/'recorder_stop').write_text('1')
            try:recorder.wait(timeout=5)
            except subprocess.TimeoutExpired:recorder.terminate();recorder.wait(timeout=5)
        for target in targets:
            for path in (target,target.with_suffix('.rpyc')):
                if path.exists():path.unlink()

if __name__=='__main__':main()
