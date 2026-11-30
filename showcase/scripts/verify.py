"""Decode the entire export, inspect stream metadata, audio, and source integrity."""
from pathlib import Path
import json
import re
import struct
import subprocess
import sys

import cv2
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[1]
FF=imageio_ffmpeg.get_ffmpeg_exe()

def atoms(path):
    out=[]
    with path.open('rb') as f:
        while True:
            b=f.read(8)
            if len(b)<8:
                break
            size,kind=struct.unpack('>I4s',b)
            if size==1:
                size=struct.unpack('>Q',f.read(8))[0]
                f.seek(size-16,1)
            elif size:
                f.seek(size-8,1)
            else:
                break
            out.append(kind.decode('ascii',errors='replace'))
    return out

def main():
    path=ROOT/'output'/'trailer_9x16.mp4'
    decode=subprocess.run([FF,'-hide_banner','-v','error','-xerror','-i',str(path),'-f','null','-'],capture_output=True)
    info=subprocess.run([FF,'-hide_banner','-i',str(path)],capture_output=True).stderr.decode('utf-8',errors='replace')
    cap=cv2.VideoCapture(str(path))
    width=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); height=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps=float(cap.get(cv2.CAP_PROP_FPS)); count=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    sheet=Image.new('RGB',(1890,960),'#d8d2bf')
    timestamps=[1.5,4.5,6.5,7.8,9,11.5,14.5,16.5,19,22.25,25,28,32,37]
    samples=[]
    for n,t in enumerate(timestamps):
        cap.set(cv2.CAP_PROP_POS_MSEC,t*1000)
        ok,frame=cap.read()
        if not ok:
            raise RuntimeError('Failed to decode at '+str(t))
        im=Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)).resize((270,480))
        ImageDraw.Draw(im).rectangle((0,449,80,479),fill='#242820')
        ImageDraw.Draw(im).text((6,458),f'{t:05.2f}s',fill='#eee7d3')
        sheet.paste(im,((n%7)*270,(n//7)*480))
        samples.append(dict(time=t,mean_luma=float(cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY).mean())))
    cap.release()
    sheet.save(ROOT/'output'/'verified_contact_sheet.jpg',quality=92)
    raw=subprocess.check_output([FF,'-v','error','-i',str(path),'-map','0:a:0','-f','f32le','-ac','2','pipe:1'])
    audio=np.frombuffer(raw,dtype='<f4')
    atom_order=atoms(path)
    capture=json.loads((ROOT/'captures'/'capture_report.json').read_text(encoding='utf-8'))
    states={v['name']:v for v in capture['clips']}
    friendship=states.get('actual_friendship_state',{})
    lunch=states.get('actual_lunch_state',{})
    result=dict(file=str(path),bytes=path.stat().st_size,width=width,height=height,fps=fps,
        frames=count,duration=count/fps,full_decode_exit=decode.returncode,
        decode_errors=decode.stderr.decode('utf-8',errors='replace'),
        h264=bool(re.search(r'Video: h264',info)),aac=bool(re.search(r'Audio: aac',info)),
        yuv420p='yuv420p' in info,audio_peak=float(np.max(np.abs(audio))),
        rec709='bt709' in info and 'unknown/unknown' not in info,
        audio_clipped_samples=int(np.sum(np.abs(audio)>=1.0)),atoms=atom_order,
        faststart=atom_order.index('moov')<atom_order.index('mdat'),samples=samples,
        actual_friendship_state=friendship,actual_lunch_state=lunch,
        capture_models=capture['renderer'].get('models'),source_fps=capture['pipe_fps'])
    result['ok']=all([width==1080,height==1920,fps==60,count==2400,decode.returncode==0,
        result['h264'],result['aac'],result['yuv420p'],result['rec709'],result['faststart'],result['audio_clipped_samples']==0,
        friendship.get('r_nines')==1,lunch.get('r_nines')==2,lunch.get('lunch_d1')=='nines'])
    (ROOT/'reports'/'video_validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    (ROOT/'reports'/'video_streams.txt').write_text(info,encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))
    subprocess.run([sys.executable,str(ROOT/'scripts'/'prepare.py'),'--verify'],check=True)
    if not result['ok']:
        raise SystemExit(1)

if __name__=='__main__':
    main()
