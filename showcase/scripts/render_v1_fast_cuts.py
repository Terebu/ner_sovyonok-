"""Compose genuine Ren'Py captures into a designed 1080x1920 / 60 fps trailer.

No images are modified in the source project. No music is read or muxed.
Only the documented Kenney CC0 interface sounds enter the audio mix.
"""
from pathlib import Path
from functools import lru_cache
import argparse
import json
import math
import subprocess
import wave

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[1]
MOD = ROOT.parent
W, H, FPS, DURATION = 1080, 1920, 60, 40
BEIGE, PAPER, INK, MUTE = '#d8d2bf', '#eee7d3', '#242820', '#777a6a'
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

# Seconds are exact multiples of 1/60. All content comes from the private engine.
SHOTS = [
 dict(start=0, duration=3, clip='menu', mode='intro', chapter='00', title=['ONE DEVELOPER.'], sub='Знакомый движок. Другой интерфейс.'),
 dict(start=3, duration=3, clip='menu', mode='ui', chapter='01', title=['CUSTOM UI'], sub='Видеоменю / собственная визуальная система'),
 dict(start=6, duration=1.25, clip='settings', mode='system', chapter='01', title=['CUSTOM UI'], sub='Настройки'),
 dict(start=7.25, duration=1.25, clip='save_slots', mode='system', chapter='01', title=['CUSTOM UI'], sub='Сохранение'),
 dict(start=8.5, duration=1.25, clip='load_slots', mode='system', chapter='01', title=['CUSTOM UI'], sub='Загрузка'),
 dict(start=9.75, duration=3.75, clip='day_splash', mode='glitch', chapter='02', title=['GLITCH', 'EFFECTS'], sub='Шейдеры сигнала / анимация текста'),
 dict(start=13.5, duration=2, clip='dialogue_unknown', mode='dialogue', chapter='03', title=['DYNAMIC', 'DIALOGUES'], sub='Имя скрыто до знакомства'),
 dict(start=15.5, duration=2, clip='dialogue_named', mode='dialogue', chapter='03', title=['DYNAMIC', 'DIALOGUES'], sub='Имя раскрывается в ходе сцены'),
 dict(start=17.5, duration=3.75, clip='expressions_2b', mode='expression', chapter='04', title=['CHARACTER', 'EXPRESSIONS'], sub='2B / смена эмоций без смены позы'),
 dict(start=21.25, duration=2.25, clip='expressions_6o', mode='expression', chapter='04', title=['CHARACTER', 'EXPRESSIONS'], sub='6O / тот же механизм, другой характер'),
 dict(start=23.5, duration=3, clip='relationship_choice', mode='choice', chapter='05', title=['RELATIONSHIP', 'SYSTEM'], sub='Оригинальный выбор из первого дня'),
 dict(start=26.5, duration=3.5, clip='relationship_response', mode='response', chapter='05', title=['RELATIONSHIP', 'SYSTEM'], sub='Предыдущее общение меняет ответ'),
 dict(start=30, duration=4, clip='sunset', mode='powered', chapter='06', title=['POWERED', "BY REN'PY"], sub='Стандартный движок. Авторские эксперименты.'),
 dict(start=34, duration=6, clip='menu', mode='end', chapter='07', title=[], sub=''),
]

@lru_cache(None)
def font(size, serif=False):
    p = Path('C:/Windows/Fonts/times.ttf' if serif else 'C:/Windows/Fonts/bahnschrift.ttf')
    if not p.exists():
        p = Path('C:/Windows/Fonts/arial.ttf')
    return ImageFont.truetype(str(p), size)

def txt(im, xy, text, size, color=INK, serif=False, anchor=None):
    ImageDraw.Draw(im).text(xy, text, font=font(size, serif), fill=color, anchor=anchor)

def rule(im, y, dark=False, inset=60):
    d=ImageDraw.Draw(im)
    color = '#696d5d' if dark else '#939482'
    d.line((inset,y,W-inset,y),fill=color,width=1)
    d.rectangle((inset,y-3,inset+6,y+3),fill=color)
    d.rectangle((W-inset-6,y-3,W-inset,y+3),fill=color)

def base(shot):
    dark=shot['mode'] in ('glitch','powered','end')
    im=Image.new('RGB',(W,H), INK if dark else BEIGE)
    fg=PAPER if dark else INK
    d=ImageDraw.Draw(im)
    # Quiet, sparse grid derived from the project's visual language.
    for x in range(60,W,64):
        d.line((x,210,x,1710),fill='#2d3128' if dark else '#d2cdbb')
    for y in range(230,1710,64):
        d.line((60,y,1020,y),fill='#2d3128' if dark else '#d2cdbb')
    txt(im,(60,116),'N : S   /   TECHNICAL EXPERIMENT',25,fg)
    txt(im,(1020,116),'WIP',25,fg,anchor='ra')
    rule(im,175,dark)
    txt(im,(60,231),shot['chapter']+'   /   SYSTEM STUDY',24,fg)
    for n,line in enumerate([] if shot['mode']=='intro' else shot['title']):
        txt(im,(55,290+n*89),line,78,fg)
    sy=491 if len(shot['title'])>1 else 425
    txt(im,(60,sy),shot['sub'],28,fg)
    rule(im,1740,dark)
    txt(im,(60,1784),'NieR: Sovyonok',28,fg,serif=True)
    txt(im,(1020,1788),'СТУДИЯ ИМЕНИ МЕНЯ',22,fg,anchor='ra')
    txt(im,(60,1835),'Техническая демонстрация / один разработчик',22,fg)
    return im

class Clip:
    def __init__(self,name):
        self.path=ROOT/'captures'/(name+'.mp4')
        self.cap=cv2.VideoCapture(str(self.path))
        self.count=int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.fps=float(self.cap.get(cv2.CAP_PROP_FPS))
        if self.count<2:
            raise RuntimeError('Missing or invalid capture: '+str(self.path))
        self.index=-1
        self.im=None

    def sample(self,progress,limit=None):
        count=min(self.count,int(limit*self.fps)) if limit else self.count
        target=min(count-1,max(0,int(progress*max(1,count-1))))
        if target==self.index:
            return self.im
        if target!=self.index+1:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES,target)
        ok,frame=self.cap.read()
        if not ok:
            raise RuntimeError('Decode failed: '+str(self.path))
        self.im=Image.fromarray(cv2.cvtColor(frame,cv2.COLOR_BGR2RGB))
        self.index=target
        return self.im

def panel(im,src,box,dest,border=True):
    x,y,w,h=dest
    crop=src.crop(box) if box else src
    crop=crop.resize((w,h),Image.Resampling.LANCZOS)
    im.paste(crop,(x,y))
    if border:
        ImageDraw.Draw(im).rectangle((x-1,y-1,x+w,y+h),outline='#8c8e7d',width=1)

def render_frame(shot,src,p,global_t):
    im=base(shot)
    mode=shot['mode']
    fg=PAPER if mode in ('glitch','powered','end') else INK
    if mode=='intro':
        txt(im,(60,340),'ONE DEVELOPER.',73)
        # The complete game frame is retained. Vertical typography fills the page.
        panel(im,src,None,(60,610,960,540))
        txt(im,(60,1230),'REWRITING',83)
        txt(im,(60,1321),'THE FAMILIAR.',83)
        rule(im,1465)
        txt(im,(60,1510),'Эксперименты с Ren’Py',36)
        txt(im,(60,1570),'на базе «Бесконечного лета»',31)
        txt(im,(60,1650),'Неофициальный проект / Work in progress',25)
    elif mode=='ui':
        panel(im,src,None,(60,610,960,540))
        txt(im,(60,1202),'DETAIL  /  АНИМИРОВАННАЯ КНОПКА',24)
        panel(im,src,(360,580,920,680),(60,1255,960,172))
        txt(im,(60,1510),'Один визуальный язык.',44)
        txt(im,(60,1574),'От главного меню до игровых экранов.',30)
        txt(im,(60,1650),'Полный экран + увеличенная деталь интерфейса',24)
    elif mode=='system':
        panel(im,src,None,(60,610,960,540))
        if shot['clip']=='settings':
            box=(405,210,880,525)
            panel(im,src,box,(300,1190,480,318))
            text='РАЗДЕЛЬНЫЕ МИКШЕРЫ / ТЕКСТ / ЭКРАН'
        else:
            box=(90,225,430,470)
            panel(im,src,box,(300,1190,480,346))
            text='ШЕСТЬ СЛОТОВ НА СТРАНИЦЕ'
        txt(im,(60,1600),text,29)
        txt(im,(60,1660),'Существующий экран проекта / запись движка',24)
    elif mode=='glitch':
        panel(im,src,None,(60,630,960,540))
        txt(im,(60,1222),'DETAIL  /  ЖИВОЙ ШЕЙДЕР ТЕКСТА',24,PAPER)
        panel(im,src,(300,240,980,470),(60,1270,960,325))
        txt(im,(60,1615),'Сигнал. Сдвиг. Восстановление.',34,PAPER)
    elif mode in ('dialogue','response'):
        panel(im,src,(350,0,930,530),(60,550,960,877))
        panel(im,src,(90,480,1190,680),(60,1460,960,175))
        if mode=='response':
            txt(im,(60,1665),'r_nines >= 1 / «Конечно, садись!»',30)
        else:
            text='ns_name() / скрытая личность' if shot['clip']=='dialogue_unknown' else 'ns_reveal_name() / знакомство'
            txt(im,(60,1665),text,29)
    elif mode=='expression':
        # Recompose an unaltered game close-up for portrait screens.
        panel(im,src,(360,0,920,650),(60,550,960,1114))
        label='2B' if shot['clip']=='expressions_2b' else '6O'
        d=ImageDraw.Draw(im)
        d.rectangle((60,1535,450,1664),fill=BEIGE)
        txt(im,(88,1554),label,62)
        txt(im,(88,1622),'ЭМОЦИИ / LIVE',22)
    elif mode=='choice':
        panel(im,src,None,(60,550,960,540))
        # Enlarge the real six-item choice list; never invent a relationship HUD.
        panel(im,src,(290,145,990,550),(60,1140,960,556))
    elif mode=='powered':
        panel(im,src,(220,0,1060,665),(60,560,960,760))
        txt(im,(60,1400),'Один разработчик.',54,PAPER)
        txt(im,(60,1480),'Интерфейс. Шейдеры. Сценарии.',34,PAPER)
        txt(im,(60,1570),'Запись реального проекта',29,PAPER)
        txt(im,(60,1630),'Авторская композиция для вертикального экрана',25,PAPER)
    elif mode=='end':
        # A quiet closing card, with a narrow live signal from the real menu.
        panel(im,src,(0,370,1280,590),(60,350,960,165))
        for k in range(5):
            ImageDraw.Draw(im).line((60,670+k*6,1020,670+k*6),fill='#727663',width=1)
        txt(im,(540,815),'NieR:',116,PAPER,serif=True,anchor='mt')
        txt(im,(540,950),'Sovyonok',130,PAPER,serif=True,anchor='mt')
        txt(im,(540,1155),'A Technical Experiment',46,PAPER,anchor='mt')
        rule(im,1280,True,inset=160)
        txt(im,(540,1355),'Студия имени меня',49,PAPER,anchor='mt')
        txt(im,(540,1470),'Work in progress',35,PAPER,anchor='mt')
        txt(im,(540,1585),'Неофициальная техническая демонстрация',25,PAPER,anchor='mt')
    # Small, continuously moving progress cursor makes 60 fps composition visible.
    d=ImageDraw.Draw(im)
    pos=60+int(960*global_t/DURATION)
    d.line((60,1740,pos,1740),fill=fg,width=3)
    d.rectangle((pos-3,1736,pos+3,1744),fill=fg)
    if mode!='end':
        txt(im,(1020,231),'REC  /  %02d:%02d'%(int(global_t)//60,int(global_t)%60),22,fg,anchor='ra')
    # Brief editorial strip displacement. The project's own shaders are captured
    # unchanged above; this is clearly part of the trailer edit, not a game feature.
    if 0.025<p<0.075 and shot['start']>0:
        band_y=640+(int(p*1000)*13)%640
        band=im.crop((60,band_y,1020,band_y+15))
        shift=12 if int(p*1000)%2 else -12
        im.paste(band,(60+shift,band_y))
        d.line((60,band_y,1020,band_y),fill=fg,width=1)
    # Short opening / closing fade, no black gaps at other cuts.
    if global_t<0.25:
        im=Image.blend(Image.new('RGB',(W,H),INK),im,min(1,global_t/0.25))
    if global_t>39.5:
        im=Image.blend(im,Image.new('RGB',(W,H),INK),min(1,(global_t-39.5)/0.5))
    return im

def sound_design():
    sr=48000
    mix=np.zeros((sr*DURATION,2),dtype=np.float32)
    events=[]
    # Effects only. No source soundtrack is ever opened.
    for s in SHOTS:
        t=s['start']
        name='start' if t in (0,9.75,34) else ('confirm' if t in (3,23.5,26.5,30) else 'click')
        events.append((t,name,0.70 if name=='start' else 0.60))
    for t in (18.2,19.1,20.0,21.8,22.4):
        events.append((t,'hover',0.4))
    for t,name,gain in events:
        path=MOD/'audio'/'ui'/(name+'.ogg')
        raw=subprocess.check_output([FFMPEG,'-v','error','-i',str(path),'-f','f32le','-ac','2','-ar',str(sr),'pipe:1'])
        samples=np.frombuffer(raw,dtype='<f4').reshape(-1,2)
        offset=int(t*sr)
        count=min(len(samples),len(mix)-offset)
        mix[offset:offset+count]+=samples[:count]*gain
    peak=float(np.max(np.abs(mix)))
    if peak>0.89:
        mix*=0.89/peak
    out=ROOT/'output'/'sound_design.ogg'
    subprocess.run([FFMPEG, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '2', '-i', 'pipe:0', '-c:a', 'libvorbis', '-q:a', '7', str(out)], input=mix.astype('<f4').tobytes(), check=True)
    return out, dict(peak_before_limiter=peak, events=events, music=False, license='Kenney CC0 1.0; see original audio/ui licenses')

def finalize_color(out):
    """Set all three Rec.709 VUI fields; stream copy preserves every frame."""
    temp=out.with_name('trailer_9x16_color_tmp.mp4')
    cmd=[FFMPEG,'-y','-hide_banner','-loglevel','error','-i',str(out),'-map','0',
         '-c','copy','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1',
         '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
         '-movflags','+faststart',str(temp)]
    subprocess.run(cmd,check=True)
    temp.replace(out)
    report_path=ROOT/'reports'/'ffmpeg_commands.json'
    report=json.loads(report_path.read_text(encoding='utf-8'))
    report['metadata_finalize']=cmd
    report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--preview-only',action='store_true')
    args=parser.parse_args()
    (ROOT/'output').mkdir(exist_ok=True)
    (ROOT/'reports').mkdir(exist_ok=True)
    clips={s['clip']:Clip(s['clip']) for s in SHOTS}
    previews=[]
    for s in SHOTS:
        im=render_frame(s,clips[s['clip']].sample(.55,2.5 if s['mode']=='choice' else None),.55,s['start']+s['duration']*.55)
        path=ROOT/'reports'/('preview_%04d.jpg'%int(s['start']*100))
        im.save(path,quality=90)
        previews.append((s,im))
    sheet=Image.new('RGB',(270*7,480*2),BEIGE)
    for n,(s,im) in enumerate(previews):
        sheet.paste(im.resize((270,480)),((n%7)*270,(n//7)*480))
    sheet.save(ROOT/'output'/'contact_sheet.jpg',quality=92)
    if args.preview_only:
        print('Preview:',ROOT/'output'/'contact_sheet.jpg')
        return
    audio,audio_report=sound_design()
    out=ROOT/'output'/'trailer_9x16.mp4'
    cmd=[FFMPEG,'-y','-hide_banner','-loglevel','warning','-f','rawvideo','-pixel_format','rgb24',
         '-video_size',f'{W}x{H}','-framerate',str(FPS),'-i','pipe:0','-i',str(audio),
         '-map','0:v:0','-map','1:a:0','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-preset','fast','-crf','18',
         '-profile:v','high','-level:v','4.2','-pix_fmt','yuv420p','-r',str(FPS),
         '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',
         '-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-t','40',
         '-metadata','title=NieR: Sovyonok - A Technical Experiment',
         '-metadata','comment=Unofficial technical showcase. Actual RenPy captures; editorial portrait composition. No music.',str(out)]
    (ROOT/'reports'/'ffmpeg_commands.json').write_text(json.dumps(dict(encode=cmd,audio=audio_report),ensure_ascii=False,indent=2),encoding='utf-8')
    with (ROOT/'reports'/'encode.log').open('wb') as log:
        proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=log,stderr=log)
        try:
            for s in SHOTS:
                count=round(s['duration']*FPS)
                for n in range(count):
                    p=n/max(1,count-1)
                    t=s['start']+n/FPS
                    src=clips[s['clip']].sample(p,2.5 if s['mode']=='choice' else None)
                    proc.stdin.write(render_frame(s,src,p,t).tobytes())
                print(f"Rendered {s['start']+s['duration']:05.2f}/40.00 s  {s['clip']}",flush=True)
        finally:
            proc.stdin.close()
        code=proc.wait()
    if code:
        raise RuntimeError('FFmpeg failed; see reports/encode.log')
    finalize_color(out)
    (ROOT/'reports'/'timeline.json').write_text(json.dumps(SHOTS,ensure_ascii=False,indent=2),encoding='utf-8')
    print('OUTPUT:',out,flush=True)

if __name__=='__main__':
    main()
