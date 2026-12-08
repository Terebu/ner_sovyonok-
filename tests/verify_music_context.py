"""Compare authored music changes with actual native command execution on all routes."""
from pathlib import Path
import json

def verify(root, output):
    cues=json.loads((root/'audit/music_context/cues.json').read_text(encoding='utf-8'))
    trace=json.loads((output/'music_context.json').read_text(encoding='utf-8'))['events']
    expected={(c['file'],c['result_line']):c for c in cues}
    seen=set(); errors=[]
    for event in trace:
        filename,line=event['location']
        relative=filename.replace('game/mods/Nier sovyonok/','')
        cue=expected.get((relative,line))
        if cue is None:continue
        seen.add((relative,line))
        if cue['track'] is None:
            if event['kind']!='stop':errors.append(dict(cue=cue,event=event))
        else:
            wanted='mods/Nier sovyonok/audio/ost/'+cue['track']+'.ogg'
            files=event.get('files',[])
            if isinstance(files,str):files=[files]
            if event['kind']!='play' or wanted not in files:errors.append(dict(cue=cue,event=event))
            elif event['loop'] is not (not cue['track'].startswith('asnam_')):errors.append(dict(cue=cue,event=event))
    missing=[cue for key,cue in expected.items() if key not in seen]
    completed_routes=json.loads((output/'edition.json').read_text(encoding='utf-8'))['routes']
    result=dict(ok=not errors and not missing,authored_cues=len(cues),observed_cues=len(seen),native_events=len(trace),routes=len({e['route'] for e in trace if e['route']<completed_routes}),errors=errors,missing=missing)
    (output/'music_context_verified.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    if not result['ok']:raise RuntimeError('Music context cue mismatch: '+str(output))
    return result
