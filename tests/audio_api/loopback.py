from pathlib import Path
import sys,time,json,wave,traceback
import soundcard as sc
import numpy as np
qa=Path(sys.argv[1]);qa.mkdir(parents=True,exist_ok=True)
speaker=sc.default_speaker()
loopback=sc.get_microphone(id=speaker.name,include_loopback=True)
(qa/'recorder_ready').write_text('WASAPI loopback',encoding='utf-8')
last=None
started=time.monotonic()
while time.monotonic()-started<600:
 if (qa/'recorder_stop').exists():break
 req=qa/'record_request.json'
 if not req.exists():time.sleep(.05);continue
 try:job=json.loads(req.read_text(encoding='utf-8'))
 except (ValueError,OSError):time.sleep(.05);continue
 if job['name']==last:time.sleep(.05);continue
 last=job['name']
 result={'name':last}
 try:
  with loopback.recorder(samplerate=44100,channels=2,blocksize=1024) as rec:
   data=rec.record(numframes=int(job.get('seconds',4)*44100))
  rms=float(np.sqrt(np.mean(data.astype(np.float64)**2)))
  peak=float(np.max(np.abs(data)))
  result.update(ok=True,rms_db=20*np.log10(max(rms,1e-12)),peak_db=20*np.log10(max(peak,1e-12)))
  pcm=np.clip(data*32767,-32768,32767).astype('<i2')
  with wave.open(str(qa/(last+'.wav')),'wb') as f:
   f.setnchannels(2);f.setsampwidth(2);f.setframerate(44100);f.writeframes(pcm.tobytes())
 except Exception:
  result.update(ok=False,error=traceback.format_exc())
 (qa/(last+'.json')).write_text(json.dumps(result),encoding='utf-8')

