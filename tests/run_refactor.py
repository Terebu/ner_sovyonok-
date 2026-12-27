"""Run retained QA sources in the installed Ren'Py; no test RPY remains active afterwards."""
from pathlib import Path
import argparse,json,os,shutil,subprocess,sys,tempfile,time,uuid

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--case',required=True,choices=('audio','audio-state','staging','cg','cleanup','platform','routes','menu','edition','edition-visual','day3-bg','scale-shadow','editorial','webp','cast','cast-visual','center','expression-catalog','expression-visual','expressions','music-context','music-playback','cabin-visual','horn','environment','environment-state','environment-postflight','literary','rain-gallery','literary-visual'))
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    root=Path(__file__).resolve().parent.parent
    game=root.parent.parent.parent
    output=(args.output or Path(tempfile.gettempdir())/('asnam-'+args.case+'-'+uuid.uuid4().hex)).resolve()
    if output.exists():raise RuntimeError('Use a new output directory')
    output.mkdir(parents=True)
    cases={
      'rain-gallery':('refactor/rain_gallery.rpy.source','ns_extra_check','extra'),
      'literary-visual':('refactor/literary_visual.rpy.source','ns_literary_visual_qa','literary_visual'),
      'literary':('refactor/literary_routes.rpy.source','ns_literary_routes_qa','literary'),
      'audio':('audio_api/refactor_b_audio_qa.rpy.source','', 'architecture_audio_result'),
      'audio-state':('refactor/audio_state.rpy.source','ns_refactor_audio_state','audio_state'),
      'environment-state':('refactor/audio_state.rpy.source','ns_refactor_audio_state','audio_state'),
      'staging':('refactor/staging.rpy.source','ns_refactor_staging','staging'),
      'cg':('refactor/cg.rpy.source','ns_refactor_cg','cg'),
      'webp':('refactor/cg.rpy.source','ns_refactor_cg','cg'),
      'cleanup':('refactor/cleanup.rpy.source','ns_refactor_cleanup','rc4_result'),
      'platform':('refactor/platform.rpy.source','ns_refactor_platform','platform'),
      'routes':(None,'ns_rc4_qa','rc4_result'),
      'edition-visual':('refactor/edition_visual.rpy.source','ns_refactor_edition_visual','edition_visual'),
      'cast-visual':('refactor/cast_visual.rpy.source','ns_cast_visual','cast_visual'),
      'horn':('refactor/horn.rpy.source','ns_horn_context','horn'),
      'environment':('refactor/edition.rpy.source','ns_refactor_edition','edition'),
      'environment-postflight':('refactor/environment.rpy.source','ns_environment_postflight','environment'),
      'cabin-visual':('refactor/cabin_visual.rpy.source','ns_cabin_visual','cabin_visual'),
      'music-playback':('refactor/music_context.rpy.source','ns_music_context_playback','music_playback'),
      'music-context':('refactor/edition.rpy.source','ns_refactor_edition','edition'),
      'expressions':('refactor/edition.rpy.source','ns_refactor_edition','edition'),
      'expression-catalog':('refactor/expression_catalog.rpy.source','ns_expression_catalog','expression_catalog'),
      'expression-visual':('refactor/cast_visual.rpy.source','ns_cast_visual','cast_visual'),
      'center':('refactor/edition.rpy.source','ns_refactor_edition','edition'),
      'cast':('refactor/edition.rpy.source','ns_refactor_edition','edition'),
      'edition':('refactor/edition.rpy.source','ns_refactor_edition','edition'),
      'editorial':('refactor/editorial.rpy.source','ns_editorial_qa','editorial'),
      'scale-shadow':('refactor/scale_shadow.rpy.source','ns_scale_shadow_qa','scale_shadow'),
      'day3-bg':('refactor/day3_backgrounds.rpy.source','ns_day3_bg_qa','day3_bg'),
      'menu':('refactor/menu.rpy.source','ns_refactor_menu','menu')}
    source,label,report=cases[args.case]
    pairs=[('refactor/common.rpy.source','ns_refactor_common_temp.rpy'),('refactor/routes.rpy.source','ns_refactor_routes_temp.rpy')]
    if source:pairs.append((source,'ns_refactor_case_temp.rpy'))
    if args.case=='environment':pairs.append(('refactor/environment.rpy.source','ns_refactor_environment_temp.rpy'))
    targets=[];recorder=None
    env=os.environ.copy()
    for key in ('NS_AUDIO_API_QA','NS_AUDIO_MISC_QA','NS_REFACTOR_CASE','NS_RC4_QA','NS_SELFTEST','NS_WEBP_QA','NS_CAST_AUDIT','NS_CAST_REQUIRE_CLEAN','NS_CENTER_AUDIT','NS_EXPRESSION_VISUAL','NS_EXPRESSION_QA','NS_MUSIC_CONTEXT_QA','NS_ENVIRONMENT_QA','NS_ENVIRONMENT_STATE'):
        env.pop(key,None)
    env.pop('PYTHONPATH',None)  # Keep Python 3 test dependencies out of RenPy's Python 2.
    env.update(NS_LAUNCH_SMOKE=str(output),RENPY_PERFORMANCE_TEST='0')
    if args.case in ('music-context','environment'):env.update(NS_CENTER_AUDIT='1',NS_CAST_AUDIT='1',NS_CAST_REQUIRE_CLEAN='1',NS_MUSIC_CONTEXT_QA='1',NS_EXPRESSION_QA='1')
    if args.case=='environment':env['NS_ENVIRONMENT_QA']='1'
    if args.case=='environment-state':env['NS_ENVIRONMENT_STATE']='1'
    if args.case=='expressions':env.update(NS_CENTER_AUDIT='1',NS_CAST_AUDIT='1',NS_CAST_REQUIRE_CLEAN='1',NS_EXPRESSION_QA='1')
    if args.case=='expression-visual':env['NS_EXPRESSION_VISUAL']='1'
    if args.case=='center':env.update(NS_CENTER_AUDIT='1',NS_CAST_AUDIT='1',NS_CAST_REQUIRE_CLEAN='1')
    if args.case=='cast':env.update(NS_CAST_AUDIT='1',NS_CAST_REQUIRE_CLEAN='1')
    if args.case=='webp':env['NS_WEBP_QA']='1'
    if args.case=='platform':env['RENPY_VARIANT']='touch pc'
    if label:env['NS_REFACTOR_CASE']=label
    else:env['NS_AUDIO_API_QA']='1'
    try:
        for src,dst in pairs:
            target=root/'tests'/dst
            if target.exists() or target.with_suffix('.rpyc').exists():raise RuntimeError('Reserved temporary test already exists: '+str(target))
            shutil.copy2(root/'tests'/src,target);targets.append(target)
        if args.case in ('audio','environment','environment-postflight'):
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
        if args.case in ('center','expressions','music-context','environment'):
            centering=json.loads((output/'center.json').read_text(encoding='utf-8'))
            if centering['offcenter_frames'] or centering['offcenter_says']:raise RuntimeError('Offcenter solo sprites; inspect center.json: '+str(output))
        if args.case in ('expressions','music-context','environment'):
            expression_result=json.loads((output/'expressions.json').read_text(encoding='utf-8'))
            if not expression_result['ok']:raise RuntimeError('Expression cue mismatch: '+str(output))
        if args.case in ('music-context','environment'):
            from verify_music_context import verify
            verify(root,output)
        if args.case in ('cg','webp','staging'):
            from verify_refactor_artifacts import verify_cg,verify_staging
            (verify_cg if args.case in ('cg','webp') else verify_staging)(output)
        if args.case in ('environment','environment-postflight'):
            environment=json.loads((output/'environment.json').read_text(encoding='utf-8'))
            if not environment['ok'] or environment['missing'] or len(environment['output'])!=3:raise RuntimeError('Incomplete environment QA: '+str(output))
        checks={k:v for k,v in data.items() if not isinstance(v,(dict,list))}
        print(json.dumps(dict(ok=True,case=args.case,output=str(output),report=report+'.json',checks=checks),ensure_ascii=False))
    finally:
        if recorder:
            (output/'recorder_stop').write_text('1')
            try:recorder.wait(timeout=5)
            except subprocess.TimeoutExpired:recorder.terminate();recorder.wait(timeout=5)
        for target in targets:
            for path in (target,target.with_suffix('.rpyc')):
                if path.exists():path.unlink()

if __name__=='__main__':main()
