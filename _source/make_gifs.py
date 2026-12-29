"""Draws the three small animated GIFs used beside the website."""
import os, random
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'gifs')
os.makedirs(OUT, exist_ok=True)
BG, DARK, BROWN, TAN, SAND, RED = (250, 243, 231), (74, 44, 23), (139, 90, 43), (196, 154, 108), (234, 217, 192), (181, 84, 47)
S, W = 3, 160


def frame():
    im = Image.new('RGB', (W * S, W * S), BG); return im, ImageDraw.Draw(im)


def down(im): return im.resize((W, W), Image.LANCZOS).convert('P', palette=Image.ADAPTIVE, colors=64)
def sc(*v): return [x * S for x in v]
def save(name, fr, dur): fr[0].save(os.path.join(OUT, name), save_all=True, append_images=fr[1:], duration=dur, loop=0, disposal=2)


def font(size):
    for f in ('consolab.ttf', 'cour.ttf', 'DejaVuSansMono-Bold.ttf'):
        try: return ImageFont.truetype(f, size * S)
        except OSError: pass
    return ImageFont.load_default(size * S)


# 1. Padlock closing
fr, du = [], []
for t in [0] * 5 + [.25, .5, .75, 1.08, 1] + [1] * 14 + [.6, .2]:
    im, d = frame(); y = 26 + 18 * t
    if t >= 1: d.ellipse(sc(10, 12, 150, 152), fill=SAND)
    d.arc(sc(50, y, 110, y + 60), 180, 360, fill=DARK, width=11 * S)
    d.rectangle(sc(50, y + 29, 60.6, y + 62), fill=DARK)
    d.rectangle(sc(99.4, y + 29, 110, y + (62 if t >= .75 else 40)), fill=DARK)
    d.rounded_rectangle(sc(38, 76, 122, 136), 10 * S, fill=BROWN)
    d.ellipse(sc(72, 92, 88, 108), fill=BG); d.rectangle(sc(77, 102, 83, 122), fill=BG)
    fr.append(down(im)); du.append(90)
save('padlock.gif', fr, du)

# 2. Plain text turning into ciphertext (Caesar shift of 3)
F, G = font(24), font(12)
P = 'SECRET'; Q = ''.join(chr((ord(c) - 65 + 3) % 26 + 65) for c in P)
random.seed(4); fr, du = [], []
for step in range(34):
    im, d = frame(); k = step - 6
    d.text(sc(80, 26), 'shift +3', font=G, fill=BROWN, anchor='mm')
    for i in range(6):
        x = 10 + i * 24; done = k > i * 3 + 2; busy = i * 3 <= k <= i * 3 + 2
        d.rounded_rectangle(sc(x, 44, x + 20, 74), 4 * S, fill=SAND); d.text(sc(x + 10, 59), P[i], font=F, fill=DARK, anchor='mm')
        d.rounded_rectangle(sc(x, 98, x + 20, 128), 4 * S, fill=BROWN if done else TAN if busy else SAND)
        if done or busy: d.text(sc(x + 10, 113), Q[i] if done else random.choice('ABCDEFGHJKLMNPQRSTUVWXYZ'), font=F, fill=BG, anchor='mm')
        if done or busy: d.line(sc(x + 10, 79, x + 10, 93), fill=BROWN, width=2 * S)
    fr.append(down(im)); du.append(100)
du[-1] = 1800
save('cipher.gif', fr, du)

# 3. Firewall: good packets pass, bad packets bounce
fr = []; N = 48
pk = [(0, 42, 1), (10, 80, 0), (20, 118, 1), (32, 60, 0), (40, 100, 1)]
for t in range(N):
    im, d = frame()
    for r in range(8):
        for c in range(2):
            x = 70 + c * 11 - (5 if r % 2 else 0)
            d.rounded_rectangle(sc(x, 12 + r * 17, x + 10, 27 + r * 17), 2 * S, fill=BROWN if (r + c) % 2 else TAN)
    for t0, y, ok in pk:
        a = (t - t0) % N
        x = -10 + a * 5.2 if ok else (-10 + a * 5.2 if a < 13 else 57.6 - (a - 13) * 5.2)
        if x < -12 or x > 172: continue
        if ok: d.rounded_rectangle(sc(x - 8, y - 7, x + 8, y + 7), 3 * S, fill=DARK); d.line(sc(x - 4, y, x - 1, y + 3, x + 4, y - 3), fill=BG, width=2 * S)
        else:
            d.rounded_rectangle(sc(x - 8, y - 7, x + 8, y + 7), 3 * S, fill=RED)
            d.line(sc(x - 3, y - 3, x + 3, y + 3), fill=BG, width=2 * S); d.line(sc(x - 3, y + 3, x + 3, y - 3), fill=BG, width=2 * S)
    fr.append(down(im))
save('firewall.gif', fr, 70)
print('gifs written')
