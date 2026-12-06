"""NieR: Sovyonok - 25 s vertical game teaser (1080x1920 / 60 fps).

Pixels: real Ren'Py captures (captures_teaser/*.mp4, 1920x1080) of the project's own
backgrounds and sprites. Dialogue lines are verbatim from story/day1_source.txt.
Editorial layer: full-bleed portrait crops with camera moves, large subtitles, beat-synced cuts.
Music: the project's menu theme mm_filess/Cold_Porcelain.ogg, cuts on its 125.5 BPM grid.
"""
from pathlib import Path
import json, math, subprocess, wave, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[1]
MOD = ROOT.parent
CAP = ROOT / 'captures_teaser'
W, H, FPS = 1080, 1920, 60
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
B = 60 / 125.5                       # one beat, seconds
MUSIC = MOD / 'mm_filess' / 'Cold_Porcelain.ogg'
MUSIC_START = 20.383 + 33 * B        # drop of the track (50.0 s) lands on beat 29 of the trailer
OFF = 0.3                            # skip the engine's own 0.25 s sprite dissolve at capture start
BEIGE, INK, PAPER = (216, 210, 191), (30, 34, 28), (238, 231, 211)
S, N2, N3 = 'СЕМЁН', '2B', None

L, R = 557, 1363                     # x of left / right sprite slot (two-person shots, 1920 px frame)
# name, capture, beats, lines [(sec, speaker, text)], camera keys [(sec, cx, zoom, top_px)]
CLIPS = [
 dict(n='hook', f='t_hook', b=5, lines=[(0, S, 'Двоечка?'), (.75, '2B', 'Нет.'), (1.35, S, 'Бибика?')],
      cam=[(0, 960, 1.55, 0), (2.4, 960, 1.75, 0)]),
 dict(n='pioneer', f='t_pioneer', b=5, lines=[(0, '2B', 'Я не пограничник.'), (.95, S, 'А кто?'), (1.45, '2B', 'Пионерка.')],
      cam=[(0, 960, 1.15, 0), (2.4, 960, 1.35, 0)]),
 dict(n='nines', f='t_nines', b=5, lines=[(0, S, 'Ты мальчик или девочка?'), (1.25, '9S', 'М-мальчик…')],
      cam=[(0, 960, 1.25, 20), (2.4, 960, 1.45, 20)]),
 dict(n='a2', f='t_a2', b=4, lines=[(0, 'A2', 'Отвали.'), (.85, S, 'И тебе доброго утра.')],
      cam=[(0, 960, 1.3, 0), (1.9, 960, 1.5, 0)]),
 dict(n='sixo', f='t_sixo', b=4, lines=[(0, '6O', 'Подождите, этот не выбрасывайте!'), (.95, '2B', '6O, нам же сказали убрать площадь.')],
      cam=[(0, L, 1.3, 0), (.8, L, 1.35, 0), (1.1, R, 1.4, 0), (1.9, R, 1.5, 0)]),
 dict(n='twins', f='t_twins', b=6, lines=[(0, 'ДЕВОЛА', 'Слушай, Попола, а он симпатичный.'), (1.25, 'ПОПОЛА', 'Девола…'), (1.95, 'ДЕВОЛА', 'Что? Я просто отметила!')],
      cam=[(0, L, 1.3, 0), (1.1, L, 1.4, 0), (1.45, R, 1.4, 0), (1.85, R, 1.45, 0), (2.15, L, 1.45, 0), (2.9, L, 1.55, 0)]),
 dict(n='white', f='t_white', b=5, lines=[(0, 'КОМАНДИР БЕЛАЯ', 'Жалобы?'), (.75, S, 'На отсутствие свободы передвижения.')],
      cam=[(0, 960, 1.3, 0), (2.4, 960, 1.5, 0)]),
 dict(n='21o', f='t_21o', b=5, lines=[(0, S, 'Что читаешь?'), (.8, '21O', 'Книгу.'), (1.5, S, 'Логично.')],
      cam=[(0, 960, 1.25, 0), (2.4, 960, 1.45, 0)]),
 dict(n='choice', f='t_choice', b=7, lines=[], cam=[]),
 dict(n='title', f='t_end', b=6, lines=[], cam=[(0, 960, 1.15, 0), (2.9, 960, 1.4, 0)]),
]
for c in CLIPS:
    c['dur'] = c['b'] * B
T0 = 0.0
for c in CLIPS:
    c['t0'] = T0; T0 += c['dur']
DURATION = T0

def font(size, serif=False, bold=False):
    p = 'C:/Windows/Fonts/' + ('timesbd.ttf' if serif and bold else 'times.ttf' if serif else 'bahnschrift.ttf')
    if not Path(p).exists(): p = 'C:/Windows/Fonts/arial.ttf'
    f = ImageFont.truetype(p, size)
    if not serif:
        try: f.set_variation_by_axes([700 if bold else 400, 100])
        except Exception: pass
    return f

def ss(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)

class Cap:
    def __init__(self, name):
        self.c = cv2.VideoCapture(str(CAP / (name + '.mp4')))
        self.n = int(self.c.get(cv2.CAP_PROP_FRAME_COUNT)); self.fps = 20.0
        self.cache = {}
    def get(self, i):
        i = min(self.n - 1, max(0, i))
        if i not in self.cache:
            if len(self.cache) > 3: self.cache.clear()
            self.c.set(cv2.CAP_PROP_POS_FRAMES, i)
            ok, f = self.c.read()
            self.cache[i] = cv2.cvtColor(f, cv2.COLOR_BGR2RGB)
        return self.cache[i]
    def at(self, t):
        x = t * self.fps; i = int(x); a = x - i
        f0 = self.get(i)
        if a < .02: return f0
        return cv2.addWeighted(f0, 1 - a, self.get(i + 1), a, 0)   # blend of two real frames

_caps = {}
def cap(name):
    return _caps.setdefault(name, Cap(name))

def cam_at(keys, t):
    if t <= keys[0][0]: k = keys[0][1:]
    elif t >= keys[-1][0]: k = keys[-1][1:]
    else:
        for a, b in zip(keys, keys[1:]):
            if a[0] <= t <= b[0]:
                u = ss((t - a[0]) / (b[0] - a[0]))
                k = tuple(a[i] + (b[i] - a[i]) * u for i in (1, 2, 3)); break
    return k

def portrait(frame, cx, zoom, top, punch=0.0):
    z = zoom * (1 + 0.07 * punch)
    ch = 1080 / z; cw = ch * 9 / 16
    x0 = min(max(cx - cw / 2, 0), 1920 - cw); y0 = min(max(top, 0), 1080 - ch)
    M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
    return cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_CUBIC)

def gradient(arr, y0, strength):
    a = arr.astype(np.float32)
    ys = np.clip((np.arange(H) - y0) / (H - y0), 0, 1) ** 1.3 * strength
    a *= (1 - ys)[:, None, None]
    return a.astype(np.uint8)

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=fnt) <= width: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def subtitle(im, speaker, text, u):
    d = ImageDraw.Draw(im)
    semyon = speaker == S
    fnt = font(64, bold=True)
    lines = wrap(d, text, fnt, 880)
    ph = 52 + 78 * len(lines)
    y1 = 1760; y0 = y1 - ph
    pop = ss(u / 0.08)
    off = int((1 - pop) * 30)
    bg, fg = (INK, PAPER) if semyon else (BEIGE, INK)
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rectangle((50, y0 + off, 1030, y1 + off), fill=bg + (int(238 * pop),), outline=(120, 124, 106, int(255 * pop)), width=2)
    od.rectangle((50, y0 + off - 46, 50 + int(d.textlength(speaker, font=font(30, bold=True))) + 44, y0 + off), fill=(150, 36, 40, int(255 * pop)) if not semyon else (PAPER + (int(255 * pop),)))
    im.paste(ov, (0, 0), ov)
    d = ImageDraw.Draw(im)
    d.text((72, y0 + off - 40), speaker, font=font(30, bold=True), fill=PAPER if not semyon else INK)
    # quick type-on (about 90 chars/s) so the line "lands" without delaying reading
    n = len(text) if u < 0 else int(len(text) * min(1, u / 0.12))
    shown = text[:max(1, n)]
    sl = wrap(d, shown, fnt, 880) if n < len(text) else lines
    for i, ln in enumerate(sl):
        d.text((80, y0 + 28 + off + i * 78), ln, font=fnt, fill=fg)
    return im

def render_clip(c, t, tp):
    """t: seconds inside this clip, tp: punch value 1->0 at the cut."""
    src = cap(c['f'])
    if c['n'] == 'choice':
        fr = src.at(2.0 + t)
        z = 1.38 + 0.12 * ss(t / c['dur'])
        return Image.fromarray(portrait(fr, 960, z, 135 + 12 * ss(t / c['dur']), tp))
    fr = src.at(OFF + t)
    cx, z, top = cam_at(c['cam'], t) if c['cam'] else (960, 1.0, 0)
    arr = portrait(fr, cx, z, top, tp)
    if c['n'] == 'title':
        arr = gradient(arr, 760, 0.88)
    else:
        arr = gradient(arr, 1150, 0.55)
    return Image.fromarray(arr)

def title_overlay(im, u):
    d = ImageDraw.Draw(im)
    a = ss((u - 0.1) / 0.25)
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    f1 = font(150, serif=True, bold=True)
    od.text((540, 1110), 'NieR:', font=f1, fill=PAPER + (int(255 * a),), anchor='ma')
    a2 = ss((u - 0.25) / 0.3)
    od.text((540, 1280), 'Совёнок', font=f1, fill=PAPER + (int(255 * a2),), anchor='ma')
    a3 = ss((u - 0.8) / 0.3)
    od.text((540, 1520), 'Неофициальный мод для «Бесконечного лета»', font=font(44), fill=BEIGE + (int(255 * a3),), anchor='ma')
    a4 = ss((u - 1.3) / 0.3)
    od.text((540, 1600), 'Work in progress', font=font(36, serif=True), fill=BEIGE + (int(255 * a4),), anchor='ma')
    im.paste(ov, (0, 0), ov)
    return im

def clip_index(t):
    for i, c in enumerate(CLIPS):
        if c['t0'] <= t < c['t0'] + c['dur']: return i
    return len(CLIPS) - 1

XF = 0.10
def compose(c, t):
    u = t - c['t0']
    im = render_clip(c, u, max(0, 1 - u / 0.22) ** 2)
    if c['n'] == 'title':
        im = title_overlay(im, u)
    else:
        cur = None
        for (ts, sp, tx) in c['lines']:
            if u >= ts: cur = (ts, sp, tx)
        if cur: im = subtitle(im, cur[1], cur[2], (u - cur[0]) if cur[0] > 0 else 9)
    return im

def frame(t):
    i = clip_index(t); c = CLIPS[i]; u = t - c['t0']
    im = compose(c, t)
    if i > 0 and u < XF:
        p = CLIPS[i - 1]
        prev = compose(p, t)           # previous clip keeps playing under the 0.1 s dissolve
        im = Image.blend(prev, im, ss(u / XF))
    out = np.asarray(im)
    end_fade = max(0, (t - (DURATION - 0.35)) / 0.35)
    if end_fade: out = (out * (1 - end_fade)).astype(np.uint8)
    return out

def sfx():
    sr = 48000; mix = np.zeros((int(sr * DURATION) + sr, 2), np.float32)
    ev = []
    for c in CLIPS:
        ev.append((c['t0'], 'click', .30))
        for (ts, sp, tx) in c['lines'][1:]:
            ev.append((c['t0'] + ts, 'hover', .22))
    ev.append((CLIPS[-1]['t0'], 'start', .45))
    for t, name, g in ev:
        raw = subprocess.check_output([FFMPEG, '-v', 'error', '-i', str(MOD / 'audio' / 'ui' / (name + '.ogg')), '-f', 'f32le', '-ac', '2', '-ar', str(sr), 'pipe:1'])
        s = np.frombuffer(raw, '<f4').reshape(-1, 2); o = int(t * sr); mix[o:o + len(s)] += s[:len(mix) - o] * g
    pk = float(np.abs(mix).max())
    if pk > .85: mix *= .85 / pk
    out = ROOT / 'output' / 'teaser_sfx.ogg'
    subprocess.run([FFMPEG, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '2', '-i', 'pipe:0', '-c:a', 'libvorbis', '-q:a', '7', str(out)], input=mix.astype('<f4').tobytes(), check=True)
    return out, ev

def main():
    (ROOT / 'output').mkdir(exist_ok=True)
    if '--preview' in sys.argv:
        ts = [0.0, 0.3, 1.0, 2.0]
        for c in CLIPS[1:]: ts += [c['t0'] + .05, c['t0'] + c['dur'] * .65]
        ts = [min(t, DURATION - .05) for t in ts][:24]
        sheet = Image.new('RGB', (216 * 8, 384 * 3))
        for n, t in enumerate(ts):
            sheet.paste(Image.fromarray(frame(t)).resize((216, 384)), ((n % 8) * 216, (n // 8) * 384))
        sheet.save(ROOT / 'output' / 'teaser_contact.jpg', quality=90); print('preview', DURATION); return
    wav, ev = sfx()
    out = ROOT / 'output' / 'nier_sovyonok_teaser.mp4'
    fc = (f"[1:a]atrim=start={MUSIC_START}:duration={DURATION},asetpts=PTS-STARTPTS,afade=t=in:d=0.12,"
          f"afade=t=out:st={DURATION - 1.4}:d=1.4,volume=0.95[m];[2:a]volume=0.8[s];[m][s]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]")
    cmd = [FFMPEG, '-y', '-hide_banner', '-loglevel', 'warning', '-f', 'rawvideo', '-pixel_format', 'rgb24', '-video_size', f'{W}x{H}',
           '-framerate', str(FPS), '-i', 'pipe:0', '-i', str(MUSIC), '-i', str(wav), '-filter_complex', fc,
           '-map', '0:v:0', '-map', '[a]', '-vf', 'scale=out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17',
           '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
           '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-t', f'{DURATION:.3f}',
           '-metadata', 'title=NieR: Sovyonok - teaser', str(out)]
    (ROOT / 'reports' / 'teaser_plan.json').write_text(json.dumps(dict(duration=DURATION, beat=B, music_start=MUSIC_START,
        clips=[{k: v for k, v in c.items() if k != 'cam'} for c in CLIPS], ffmpeg=cmd), ensure_ascii=False, indent=2), encoding='utf-8')
    with (ROOT / 'reports' / 'teaser_encode.log').open('wb') as log:
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=log, stderr=log)
        try:
            for n in range(int(round(DURATION * FPS))):
                pr.stdin.write(frame(n / FPS).tobytes())
                if n % 120 == 0: print(f'{n / FPS:5.1f}s', flush=True)
        finally:
            pr.stdin.close()
        if pr.wait(): raise RuntimeError('ffmpeg failed')
    print('OUTPUT', out, DURATION)

if __name__ == '__main__':
    main()
