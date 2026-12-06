"""Compose genuine Ren'Py captures into a paced 1080x1920 / 60 fps vertical trailer (v2).

v2 changes vs. the first cut (kept as render_v1_fast_cuts.py):
  * long scenes with continuous camera motion instead of 1-second slides;
  * full-bleed portrait framing, typed / glitch-resolved typography;
  * cross-dissolve transitions with a short editorial glitch (no swipes);
  * the main-menu theme (mm_filess/Cold_Porcelain.ogg) is the music bed, with
    its energy drop aligned to the relationship-system scene.

Nothing in the game project is modified. Game pixels come only from captures/*.mp4.
Slice jitter, RGB split, scanlines and typography are editorial overlays.
"""
from pathlib import Path
from functools import lru_cache
import argparse, json, math, random, subprocess, wave

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

ROOT = Path(__file__).resolve().parents[1]
MOD = ROOT.parent
W, H, FPS, DURATION = 1080, 1920, 60, 40.0
BEIGE, PAPER, INK = (216, 210, 191), (238, 231, 211), (36, 40, 32)
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
MUSIC = MOD / 'mm_filess' / 'Cold_Porcelain.ogg'
MUSIC_START = 22.3          # track second 48.4 (energy drop) lands at trailer 26.1 s
XF = 0.5                    # cross-dissolve length, seconds

# name, start, duration, clip, dark
SCENES = [
 ('intro',    0.0, 3.2, 'menu', True),
 ('menu',     3.2, 3.0, 'menu', False),
 ('system',   6.2, 2.7, 'settings', False),
 ('glitch',   8.9, 4.1, 'day_splash', True),
 ('dlg1',    13.0, 2.4, 'dialogue_unknown', False),
 ('dlg2',    15.4, 2.9, 'dialogue_named', False),
 ('expr1',   18.3, 4.3, 'expressions_2b', False),
 ('expr2',   22.6, 3.5, 'expressions_6o', False),
 ('rel1',    26.1, 4.2, 'relationship_choice', False),
 ('rel2',    30.3, 2.4, 'relationship_response', False),
 ('powered', 32.7, 2.5, 'sunset', True),
 ('end',     35.2, 4.8, 'menu', True),
]
SFX = [(0.0,'start',.5),(3.2,'confirm',.35),(6.2,'click',.35),(8.9,'start',.4),(13.0,'click',.3),
       (15.4,'click',.3),(18.3,'confirm',.35),(22.6,'click',.3),(26.1,'confirm',.5),(30.3,'click',.35),
       (32.7,'start',.4),(35.2,'start',.45)]

# ---------------------------------------------------------------- helpers
@lru_cache(None)
def font(size, serif=False):
    p = Path('C:/Windows/Fonts/times.ttf' if serif else 'C:/Windows/Fonts/bahnschrift.ttf')
    if not p.exists():
        p = Path('C:/Windows/Fonts/arial.ttf')
    return ImageFont.truetype(str(p), size)

def ss(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)

class Clip:
    def __init__(self, name):
        self.cap = cv2.VideoCapture(str(ROOT / 'captures' / (name + '.mp4')))
        self.count = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 20
        if self.count < 2:
            raise RuntimeError('bad capture ' + name)
        self.idx, self.img = -1, None
    def at(self, t):
        i = min(self.count - 1, max(0, int(t * self.fps)))   # holds the last real frame
        if i != self.idx:
            if i != self.idx + 1:
                self.cap.set(cv2.CAP_PROP_POS_FRAMES, i)
            ok, f = self.cap.read()
            if not ok:
                return self.img
            self.img, self.idx = cv2.cvtColor(f, cv2.COLOR_BGR2RGB), i
        return self.img

_clips = {}
def clip(name):
    if name not in _clips:
        _clips[name] = Clip(name)
    return _clips[name]

def view(src, w, h, cx, cy, scale, tint=None):
    """Window onto the capture centred on (cx,cy); blurred cover fills any margin."""
    s = max(w / 1280, h / 720)
    small = cv2.resize(src, (max(8, int(1280 * s / 10)), max(8, int(720 * s / 10))), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), 3)
    bg = cv2.resize(small, (int(1280 * s), int(720 * s)))
    ox, oy = (bg.shape[1] - w) // 2, (bg.shape[0] - h) // 2
    bg = (bg[oy:oy + h, ox:ox + w].astype(np.float32) * 0.6 + np.array(INK, np.float32) * 0.4)
    M = np.float32([[scale, 0, w / 2 - cx * scale], [0, scale, h / 2 - cy * scale]])
    fg = cv2.warpAffine(src, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)
    mk = cv2.warpAffine(np.full(src.shape[:2], 255, np.uint8), M, (w, h), flags=cv2.INTER_LINEAR)[..., None] / 255.0
    out = fg * mk + bg * (1 - mk)
    return out.astype(np.uint8)

def scan(arr, t):
    """Fine scanlines + slow rolling band; purely cosmetic."""
    a = arr.astype(np.float32)
    a[::3] *= 0.93
    y = int((t * 160) % (arr.shape[0] + 200)) - 100
    a[max(0, y):max(0, y + 60)] *= 1.05
    return np.clip(a, 0, 255).astype(np.uint8)

def rgb_split(arr, k):
    k = int(k)
    if k <= 0: return arr
    o = arr.copy(); o[..., 0] = np.roll(arr[..., 0], k, 1); o[..., 2] = np.roll(arr[..., 2], -k, 1); return o

def slices(arr, rnd, n, amp):
    o = arr.copy(); h = arr.shape[0]
    for _ in range(n):
        y = rnd.randrange(0, h - 10); hh = rnd.randrange(4, 40); dx = rnd.randrange(-amp, amp + 1)
        o[y:y + hh] = np.roll(arr[y:y + hh], dx, 1)
    return o

GLY = '▯#/\\01_<>'
def resolve(text, u, start, cps=26.0, rnd=None):
    """Typed text whose newest characters flicker through glyphs before settling."""
    n = (u - start) * cps
    if n <= 0: return ''
    k = int(n)
    if k >= len(text): return text
    rnd = rnd or random
    return text[:k] + ''.join(rnd.choice(GLY) for _ in range(min(2, len(text) - k)))

def T(d, xy, s, size, col, serif=False, anchor='la'):
    d.text(xy, s, font=font(size, serif), fill=col, anchor=anchor)

# ---------------------------------------------------------------- chrome / scenes
TITLES = {
 'menu': ('CUSTOM UI',), 'system': ('CUSTOM UI',), 'glitch': ('GLITCH', 'EFFECTS'),
 'dlg1': ('DYNAMIC', 'DIALOGUES'), 'dlg2': ('DYNAMIC', 'DIALOGUES'),
 'expr1': ('CHARACTER', 'EXPRESSIONS'), 'expr2': ('CHARACTER', 'EXPRESSIONS'),
 'rel1': ('RELATIONSHIP', 'SYSTEM'), 'rel2': ('RELATIONSHIP', 'SYSTEM'),
 'powered': ('POWERED', "BY REN'PY"),
}
CHAPTER = {'menu':'01','system':'01','glitch':'02','dlg1':'03','dlg2':'03','expr1':'04','expr2':'04','rel1':'05','rel2':'05','powered':'06'}
CAPTION = {
 'menu': ('Видеоменю и собственная кнопка', 'Movie-канал / ATL nier_menu_glitch / nier.menu_signal'),
 'system': ('Настройки · сохранение · загрузка', 'nier_settings / nier_slots(mode="save" | "load")'),
 'glitch': ('Шейдер текста и сигнала', 'ns_day_splash / nier.text_reveal'),
 'dlg1': ('Имя скрыто, пока не знакомы', 'ns_name() / ns_unknown_name_displayable'),
 'dlg2': ('…и раскрывается по ходу сцены', 'ns_reveal_name("twob")'),
 'expr1': ('2B · одна поза, разные эмоции', 'neutral -> strict -> smile -> blush'),
 'expr2': ('6O · тот же механизм', 'neutral -> surprised -> smile -> blush'),
 'rel1': ('Реальный выбор первого дня', 'menu ns_d1_s08 / счётчики r_*'),
 'rel2': ('Прошлое общение меняет ответ', 'if r_nines >= 1  ->  «Конечно, садись!»'),
 'powered': ('Стандартный движок. Авторские эксперименты.', "Ren'Py 7.4 / один разработчик"),
}

def chrome(im, name, u, t, dark, rnd):
    d = ImageDraw.Draw(im)
    fg = PAPER if dark else INK
    grid = (45, 49, 40) if dark else (208, 203, 186)
    for x in range(60, W, 64): d.line((x, 200, x, 1730), fill=grid)
    for y in range(220, 1730, 64): d.line((60, y, 1020, y), fill=grid)
    return d

def head_foot(im, name, u, t, dark, rnd):
    d = ImageDraw.Draw(im); fg = PAPER if dark else INK
    rule = (105, 109, 93) if dark else (147, 148, 130)
    T(d, (60, 78), 'N : S   /   TECHNICAL EXPERIMENT', 25, fg); T(d, (1020, 78), 'WIP', 25, fg, anchor='ra')
    d.line((60, 130, 1020, 130), fill=rule, width=1)
    if name in CHAPTER:
        T(d, (60, 160), CHAPTER[name] + '   /   SYSTEM STUDY', 24, fg)
        T(d, (1020, 160), 'REC  %02d:%02d' % (int(t) // 60, int(t) % 60), 22, fg, anchor='ra')
    d.line((60, 1790, 1020, 1790), fill=rule, width=1)
    pos = 60 + int(960 * t / DURATION)
    d.line((60, 1790, pos, 1790), fill=fg, width=3); d.rectangle((pos - 3, 1786, pos + 3, 1794), fill=fg)
    T(d, (60, 1822), 'NieR: Sovyonok', 28, fg, serif=True)
    T(d, (1020, 1826), 'СТУДИЯ ИМЕНИ МЕНЯ', 22, fg, anchor='ra')

def title_block(im, name, u, rnd, dark):
    d = ImageDraw.Draw(im); fg = PAPER if dark else INK
    lines = TITLES[name]
    for n, line in enumerate(lines):
        s = resolve(line, u, 0.05 + 0.25 * n, 44, rnd)
        T(d, (55, 205 + n * 86), s, 78, fg)
    if u > 0.2 and u < 0.4:   # tiny blink on the cursor
        pass
    cy = 205 + len(lines) * 86 + 18
    d.rectangle((60, cy, 60 + int(120 * ss((u - 0.3) / 0.5)), cy + 4), fill=fg)

def caption_block(im, name, u, rnd, dark, y=1600):
    d = ImageDraw.Draw(im); fg = PAPER if dark else INK
    a, b = CAPTION[name]
    T(d, (60, y), resolve(a, u, 0.35, 38, rnd), 44, fg)
    T(d, (60, y + 70), resolve(b, u, 0.6, 52, rnd), 25, fg)

def media(im, arr, rect, dark):
    x, y, w, h = rect
    im.paste(Image.fromarray(arr), (x, y))
    ImageDraw.Draw(im).rectangle((x - 1, y - 1, x + w, y + h), outline=(140, 142, 125), width=1)

def scene_frame(name, u, t):
    start, dur, cname, dark = next((s[1], s[2], s[3], s[4]) for s in SCENES if s[0] == name)
    rnd = random.Random(int(t * 60) * 7919 + sum(map(ord, name)))
    im = Image.new('RGB', (W, H), INK if dark else BEIGE)
    chrome(im, name, u, t, dark, rnd)
    src = clip(cname).at(u)
    p = u / dur
    # signal pulse right after a scene arrives
    pulse = max(0.0, 1 - u / 0.6)

    if name == 'intro':
        d = ImageDraw.Draw(im)
        lines = ['> N:S / TECHNICAL EXPERIMENT', '> ENGINE ........ REN\'PY 7.4', '> DEVELOPERS .... 1', '> INTERFACE ..... CUSTOM', '> SIGNAL ........ LOCKED']
        for i, ln in enumerate(lines):
            T(d, (60, 330 + i * 54), resolve(ln, u, 0.15 + i * 0.32, 36, rnd), 30, PAPER)
        if int(u * 3) % 2 == 0: d.rectangle((60, 620, 84, 650), fill=PAPER)
        big = resolve('ONE DEVELOPER.', u, 1.6, 22, rnd)
        T(d, (55, 760), big, 100, PAPER)
        T(d, (60, 880), resolve('Знакомый движок. Другой интерфейс.', u, 2.2, 30, rnd), 34, PAPER)
        # the real menu emerges as a live, thin signal strip that widens
        k = ss((u - 1.9) / 1.2)
        hh = max(2, int(560 * k))
        arr = view(src, 960, hh, 640, 360, 0.75 + 0.1 * p)
        im.paste(Image.fromarray(scan(arr, t)), (60, 1000 + (560 - hh) // 2))
        head_foot(im, name, u, t, dark, rnd)
        out = np.asarray(im)
        return rgb_split(out, 4 * max(0, 1 - abs(u - 1.6) / .15)) if abs(u - 1.6) < .15 else out

    if name == 'end':
        d = ImageDraw.Draw(im)
        arr = view(src, 960, 165, 640, 430, 1.0)
        im.paste(Image.fromarray(scan(arr, t)), (60, 300))
        for k in range(5): d.line((60, 520 + k * 6, 1020, 520 + k * 6), fill=(114, 118, 99))
        items = [(660, 'NieR:', 124, True, 0.2), (800, 'Sovyonok', 140, True, 0.7),
                 (1030, 'A Technical Experiment', 48, False, 1.3), (1250, 'Студия имени меня', 52, False, 1.9),
                 (1360, 'Work in progress', 36, False, 2.4)]
        for y, s, sz, serif, st in items:
            T(d, (540, y), resolve(s, u, st, 22 if sz > 60 else 34, rnd), sz, PAPER, serif=serif, anchor='ma')
        d.line((160, 1170, 920, 1170), fill=(114, 118, 99), width=1)
        T(d, (540, 1520), resolve('Неофициальная техническая демонстрация', u, 3.0, 40, rnd), 25, PAPER, anchor='ma')
        head_foot(im, name, u, t, dark, rnd)
        out = np.asarray(im).astype(np.float32)
        f = ss((u - 3.9) / 0.9)       # settle into black on the final beat
        out = out * (1 - f) + np.array(INK, np.float32) * f
        return out.astype(np.uint8)

    d = ImageDraw.Draw(im)
    title_block(im, name, u, rnd, dark)
    rect = (0, 400, 1080, 1130)  # full-bleed window
    if name == 'menu':
        z = 0.84 + 1.15 * ss((u - 0.3) / 2.4)
        arr = view(src, 1080, 1130, 640 + 0 * z, 360 + 190 * ss((u - 0.3) / 2.4), z)
    elif name == 'system':
        k = ss((u - 0.0) / 2.0)
        arr = view(src, 1080, 800, 640 + 180 * k, 360 - 30 * k, 1.05 + 0.65 * k)
        win2 = view(clip('save_slots').at(u), 520, 300, 640, 360, 0.62)
        win3 = view(clip('load_slots').at(u), 520, 300, 640, 360, 0.62)
        arr = np.vstack([arr, np.full((20, 1080, 3), BEIGE, np.uint8), np.hstack([win2, np.full((300, 40, 3), BEIGE, np.uint8), win3])])
        arr = arr[:1130]
        ImageDraw.Draw(im)
    elif name == 'glitch':
        z = 1.1 + 0.9 * ss(u / 3.5)
        arr = view(src, 1080, 1130, 640, 360, z)
        amp = 6 + 22 * (0.5 + 0.5 * math.sin(u * 9)) ** 4 + 40 * pulse
        arr = slices(arr, rnd, 3 + int(6 * pulse), int(8 + 30 * pulse))
        arr = rgb_split(arr, amp)
    elif name in ('dlg1', 'dlg2'):
        z = 1.55 + 0.12 * p
        top = view(src, 1080, 900, 640, 300, z)
        box = view(src, 1080, 205, 640, 590, 0.98)
        arr = np.vstack([top, np.full((25, 1080, 3), BEIGE, np.uint8), box])
    elif name in ('expr1', 'expr2'):
        arr = view(src, 1080, 1130, 640, 290 + 18 * p, 1.52 + 0.14 * p)
    elif name == 'rel1':
        arr = view(src, 1080, 1130, 640, 330, 0.98 + 0.7 * ss((u - 0.4) / 3.2))
    elif name == 'rel2':
        top = view(src, 1080, 840, 640, 300, 1.45 + 0.1 * p)
        box = view(src, 1080, 205, 640, 590, 0.98)
        arr = np.vstack([top, np.full((25, 1080, 3), BEIGE, np.uint8), box])
    elif name == 'powered':
        arr = view(src, 1080, 1130, 640, 330, 1.4 + 0.15 * p)
    arr = scan(arr, t)
    if pulse > 0 and name != 'glitch':
        arr = rgb_split(slices(arr, rnd, 4, 30), 10 * pulse)
    media(im, arr, (0, 400, 1080, arr.shape[0]), dark)
    caption_block(im, name, u, rnd, dark, y=1590 if arr.shape[0] > 1000 else 1590)
    head_foot(im, name, u, t, dark, rnd)
    return np.asarray(im)

# ---------------------------------------------------------------- timeline
def scene_at(t):
    for i, s in enumerate(SCENES):
        if s[1] <= t < s[1] + s[2]: return i
    return len(SCENES) - 1

def frame(t):
    i = scene_at(t); s = SCENES[i]; u = t - s[1]
    out = scene_frame(s[0], u, t)
    if i > 0 and u < XF:
        pv = SCENES[i - 1]
        prev = scene_frame(pv[0], t - pv[1], t)
        a = ss(u / XF)
        rnd = random.Random(int(t * 60))
        mid = prev.astype(np.float32) * (1 - a) + out.astype(np.float32) * a
        mid = mid.astype(np.uint8)
        k = math.sin(a * math.pi)                       # strongest in the middle of the dissolve
        mid = slices(mid, rnd, int(3 + 8 * k), int(6 + 26 * k))
        out = rgb_split(mid, 12 * k)
    if t < 0.4:
        f = ss(t / 0.4); out = (out * f).astype(np.uint8)
    return out

# ---------------------------------------------------------------- audio
def sound_design():
    sr = 48000
    mix = np.zeros((int(sr * DURATION), 2), np.float32)
    for t, name, g in SFX:
        raw = subprocess.check_output([FFMPEG, '-v', 'error', '-i', str(MOD / 'audio' / 'ui' / (name + '.ogg')), '-f', 'f32le', '-ac', '2', '-ar', str(sr), 'pipe:1'])
        s = np.frombuffer(raw, '<f4').reshape(-1, 2); o = int(t * sr); c = min(len(s), len(mix) - o)
        mix[o:o + c] += s[:c] * g
    pk = float(np.abs(mix).max())
    if pk > 0.89: mix *= 0.89 / pk
    out = ROOT / 'output' / 'sound_design.ogg'
    subprocess.run([FFMPEG, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '2', '-i', 'pipe:0', '-c:a', 'libvorbis', '-q:a', '7', str(out)], input=mix.astype('<f4').tobytes(), check=True)
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--preview-only', action='store_true'); a = ap.parse_args()
    (ROOT / 'output').mkdir(exist_ok=True); (ROOT / 'reports').mkdir(exist_ok=True)
    marks = [s[1] + s[2] * .6 for s in SCENES] + [s[1] + 0.25 for s in SCENES[1:]]
    sheet = Image.new('RGB', (180 * 8, 320 * 3))
    for n, t in enumerate(sorted(marks)[:24]):
        sheet.paste(Image.fromarray(frame(min(t, 39.9))).resize((180, 320)), ((n % 8) * 180, (n // 8) * 320))
    sheet.save(ROOT / 'output' / 'contact_sheet.jpg', quality=90)
    if a.preview_only:
        print('preview ok'); return
    sfx = sound_design()
    out = ROOT / 'output' / 'trailer_9x16.mp4'
    fc = (f"[1:a]atrim=start={MUSIC_START}:duration={DURATION},asetpts=PTS-STARTPTS,afade=t=in:d=1.5,"
          f"afade=t=out:st={DURATION-3.5}:d=3.5,volume=0.9[m];[2:a]volume=0.8[s];"
          "[m][s]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]")
    cmd = [FFMPEG, '-y', '-hide_banner', '-loglevel', 'warning', '-f', 'rawvideo', '-pixel_format', 'rgb24', '-video_size', f'{W}x{H}',
           '-framerate', str(FPS), '-i', 'pipe:0', '-i', str(MUSIC), '-i', str(sfx), '-filter_complex', fc,
           '-map', '0:v:0', '-map', '[a]', '-vf', 'scale=out_color_matrix=bt709', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18',
           '-profile:v', 'high', '-level:v', '4.2', '-pix_fmt', 'yuv420p', '-r', str(FPS),
           '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
           '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', '-t', str(int(DURATION)),
           '-metadata', 'title=NieR: Sovyonok - A Technical Experiment',
           '-metadata', 'comment=Unofficial technical showcase. Actual RenPy captures; editorial portrait composition. Music: project menu theme.', str(out)]
    (ROOT / 'reports' / 'ffmpeg_commands.json').write_text(json.dumps(dict(encode=cmd, music=str(MUSIC), music_start=MUSIC_START, scenes=SCENES), ensure_ascii=False, indent=2), encoding='utf-8')
    with (ROOT / 'reports' / 'encode.log').open('wb') as log:
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=log, stderr=log)
        try:
            for n in range(int(DURATION * FPS)):
                pr.stdin.write(frame(n / FPS).tobytes())
                if n % 300 == 0: print(f'{n / FPS:5.1f}s', flush=True)
        finally:
            pr.stdin.close()
        code = pr.wait()
    if code: raise RuntimeError('ffmpeg failed; see reports/encode.log')
    print('OUTPUT:', out)

if __name__ == '__main__':
    main()
