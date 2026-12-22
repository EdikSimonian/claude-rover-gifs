"""Jokes 48-100."""
import math, random
from engine import gif, HEART, SPARK, MINI, scenery, rgb
import numpy as np

NOTE = ['.##', '.#.', '.#.', '##.', '##.']
def note(f, x, y, c): f.spr(x, y, [r.replace('#', '@') for r in NOTE], {'@': c})

# ---- everyday life on Mars ---------------------------------------------------
@gif(70)
def traffic(f):
    "The only traffic light on Mars."
    green = f.on(50, 53)
    f.rover(-7, 0, f.st(0, 'open', 14, 'flat', 28, 'shut', 48, 'shut', 51, 'wide', 56, 'angry', 64, 'open'), lx=1 if f.i < 14 else 0, w=0)
    f.rect(27, 14, 2, 14, 'a'); f.rect(24, 1, 8, 14, 'k')
    for j, (on, c) in enumerate(((not green, 'r'), (False, 'y'), (green, 'g'))): f.rect(26, 2 + j * 4, 4, 3, c if on else 'A')
    if f.on(26, 50):
        f.line(2, 12, 8, 6, 's'); f.line(2, 8, 8, 12, 's'); f.px(5, 9, 'k'); f.px(5, 10, 'k')
        f.text(18, 8 - f.i // 3 % 3, 'Z', 'w')

@gif(62)
def ticket(f):
    "No parking. Anywhere. Ever."
    f.rover(-7, 0, f.st(0, 'happy', 14, 'shut', 34, 'wide', 44, 'dollar', 48, 'sad', 58, 'happy'), arm='out' if f.on(36, 56) else 'rest')
    f.rect(28, 12, 1, 16, 's'); f.disc(28, 9, 3, 'w'); f.ring(28, 9, 3, 'r'); f.text(27, 7, 'P', 'k'); f.line(26, 7, 30, 11, 'r')
    x = f.k(0, 32, 14, 32, 24, 12, 34, 12, 46, 34); f.drone(x, 3 if x < 32 else 3, body={'b': 'r' if f.i // 2 % 2 else 'b'})
    if f.on(28, 36): f.rect(15, 9, 4, 5, 'y')
    if f.on(36, 56): f.rect(18, 11, 14, 9, 'y'); f.text(20, 13, '-99', 'r')

@gif(66)
def elevator(f):
    "Going up?"
    o = f.kf(0, 0, 8, 0, 13, 6, 24, 6, 28, 0, 44, 0, 49, 6, 60, 6, 64, 0)
    fl = f.st(0, 'G', 30, '1', 34, '2', 38, '3', 44, 'G')
    x = f.k(0, -12, 12, -12, 22, 8)
    f.rect(14, 0, 18, 28, '50586e'); f.rect(20, 1, 6, 7, 'k'); f.text(22, 2, fl, 'y')
    f.rect(16, 9, 14, 19, '1c1c28')
    keep = f.a.copy()
    if f.on(44, 64): f.rover(7, -1, 'dizzy', vflip=True, shadow=0); f.a[:, :16] = keep[:, :16]; f.a[:, 30:] = keep[:, 30:]; f.a[:9] = keep[:9]
    d = round(7 - o)
    if f.i > 22: f.rect(16, 9, d, 19, 's'); f.rect(30 - d, 9, d, 19, 's'); f.rect(16 + d - 1, 9, 1, 19, 'a')
    else:
        f.rect(16, 9, d, 19, 's'); f.rect(30 - d, 9, d, 19, 's'); f.rect(16 + d - 1, 9, 1, 19, 'a')
    if f.i < 26:
        keep = f.a.copy()
        f.rover(x, 0, f.st(0, 'open', 9, 'happy'), w=f.i if f.on(12, 22) else 0, arm=(26, 15), clip=(lambda X, Y: X < 30) if f.i > 16 else None, shadow=f.i < 14)
        if f.i > 22: f.rect(16, 9, d, 19, 's'); f.rect(30 - d, 9, d, 19, 's')

@gif(60)
def trampoline(f):
    "Higher. Higher. Too high."
    i = f.i
    if i < 8: h = 8 * math.sin(math.pi * i / 8)
    elif i < 20: h = 16 * math.sin(math.pi * (i - 8) / 12)
    elif i < 50: h = min(60, 62 * math.sin(math.pi * (i - 20) / 30))
    else: h = 4 * abs(math.sin(math.pi * (i - 50) / 5)) * (60 - i) / 10
    s = 2 if h < 1.5 else 0
    f.rover(0, -4 - round(h) + s, f.st(0, 'happy', 20, 'star', 26, 'wide', 44, 'wide', 50, 'dizzy', 57, 'happy'), arm='up' if h > 5 else 'rest', shadow=0, w=i)
    f.rect(4, 26 + s // 2, 24, 1, 'b'); f.rect(5, 27, 1, 4, 's'); f.rect(26, 27, 1, 4, 's')
    if f.on(28, 42): f.disc(16, 5, 2, 'l'); f.text(6, 12, 'BYE!', 'w', 'k')

@gif(66, night=True)
def ghost(f):
    "Boo! Oh. It's you."
    rev = f.i >= 40
    f.rover(-7, 0, f.st(0, 'open', 14, 'wide', 40, 'flat', 58, 'open'), arm='up' if f.on(16, 38) and f.i % 4 < 2 else 'rest')
    x = f.k(0, 34, 12, 21, 58, 21, 65, 34); y = 8 + round(1.5 * math.sin(f.i * .5))
    if not rev:
        for q in range(11):
            top = [4, 2, 1, 0, 0, 0, 0, 0, 1, 2, 4][q]; f.rect(x + q, y + top, 1, 15 - top + (q + f.i // 3) % 3 % 2, 'w')
        f.rect(x + 3, y + 4, 2, 3, 'k'); f.rect(x + 7, y + 4, 2, 3, 'k'); f.rect(x + 5, y + 9, 2, 2, 'k')
        if f.on(14, 32): f.text(18, 1, 'BOO!', 'w')
    else:
        f.drone(x + 1, y); d = f.k(40, 0, 46, 11)
        f.rect(x + 1, 14 + d, 9, 3, 'w'); f.px(x + 3, 15 + d, 'k'); f.px(x + 7, 15 + d, 'k')
        if f.on(46, 56): f.say(19, 0, 'HA', tail=26)

@gif(64, night=True)
def vampire(f):
    "Forgot about the sunrise."
    sun = f.kf(0, 0, 24, 0, 40, 1, 52, 1, 58, 0)
    if sun: f.a = f.a * (1 - sun) + scenery(False) * sun
    ash = f.on(38, 56)
    if not ash:
        f.rover(-4, 0, f.st(0, 'angry', 24, 'wide', 56, 'angry'), arm='up' if f.on(6, 20) else 'rest', shadow=1)
        f.spr(1, 12, ['R', 'RR', 'RR', 'RR', 'RR', 'RR', 'RRR', 'RRR', 'RRR', 'RRR', 'RRRR', 'RRRR', 'R.RR'], {'R': 'R'})
        f.rect(9, 18, 1, 2, 'w'); f.rect(17, 18, 1, 2, 'w')
        if f.on(30, 38):
            for q in range(4): f.disc(6 + 4 * q, 11 - (f.i - 30 + q) % 6, 1, 's', .7)
    else:
        f.spr(4, 24, ['.....ss.....', '...ssssss...', '..skksskks..', 'ssssssssssss'])
    if f.on(6, 22): f.say(17, 0, 'BLA', tail=19)

@gif(64)
def sandman(f):
    "Sand sculpture. Best work yet."
    f.rover(-9, 0, f.st(0, 'open', 20, 'happy', 34, 'wide', 44, 'sad', 60, 'open'), arm='out' if f.on(4, 18) and f.i % 4 < 2 else 'up' if f.on(20, 32) else 'rest', lx=1 if f.i < 34 else 0)
    h = f.k(0, 0, 18, 24); S = 'e0b070'
    if f.i < 38:
        f.rover(10, 0, 'open' if f.i < 30 else 'wink', body=S, hflip=True, arm='up' if f.on(24, 34) else 'rest', dish=0, clip=lambda x, y: y > 28 - h, lens=S, shadow=0, wheels=1)
        for y in range(4, 28):
            for x in range(17, 32):
                if y > 28 - h and tuple(f.a[y, x]) in [tuple(rgb(c)) for c in ('s', 'm', 't', '4b4b5e', '2b2b3a')]: f.a[y, x] = rgb('c89858')
    else:

        t = f.k(38, 16, 44, 3, 58, 3, 63, 0)
        for r in range(t): f.rect(24 - min(6, r + 2), 28 - t + r, 2 * min(6, r + 2), 1, S)
        f.dust(24, 24, f.i - 38, 14, S, 1.5)
    if f.on(34, 38): None; f.px(24, 10 + (f.i - 34), 'w') if f.i >= 34 and f.i < 38 else None

@gif(56)
def yoyo(f):
    "Walk the rover."
    y = f.k(0, 12, 5, 24, 10, 12, 15, 24, 20, 12, 25, 24, 30, 26, 38, 26, 55, 12)
    f.on(38, 52)
    ry = 0
    f.rover(-6, ry, f.st(0, 'happy', 27, 'flat', 38, 'wide', 44, 'dizzy', 52, 'happy'), arm=(29, 15) if f.i < 40 or f.i > 50 else 'up')
    if f.i < 30 or f.i >= 52:
        f.line(23, 16, 23, y, 'w'); f.disc(23, y + 1, 2, 'r'); f.px(23, y + 1, 'w')
    elif f.i < 38: f.line(23, 16, 23, 25, 'w'); f.disc(23, 26, 2, 'r'); f.px(22 + f.i % 2, 26, 'w')
    else:
        a = (f.i - 38) * .9
        for q in range(16): f.px(10 + 10 * math.cos(q * .5 + a), 17 + 5 * math.sin(q * .5 + a) + q * .4, 'w')
        f.disc(10 + 11 * math.cos(a), 17 + 7 * math.sin(a), 2, 'r')

@gif(64)
def limbo(f):
    "How low can you go? Not this low."
    x = f.k(0, -16, 20, -5, 34, 5, 40, 5, 63, 32); s = f.k(0, 0, 16, 0, 22, 5, 36, 5, 42, 0)
    f.on(34, 46)
    f.rect(18, 9, 1, 19, 'n'); f.rect(30, 9, 1, 19, 'n')
    if not f.on(34, 60): f.rect(17, 13, 15, 1, 'y')
    f.rover(x, s, f.st(0, 'happy', 18, 'flat', 34, 'dead', 46, 'happy'), w=f.i, mast=-5 if s > 3 else 0, clip=None if s < 3 else (lambda X, Y: Y < 24), dish=1)
    if s >= 3: [f.wheel(x + c, 26, f.i + c) for c in (11, 17, 23)]
    if f.on(34, 46): t = f.i - 34; f.line(18 + t, 13 - 2 * t + .3 * t * t, 31, 12 + t, 'y')
    if f.on(4, 16): note(f, 24, 2 + f.i // 3 % 2, 'y'); note(f, 28, 4 - f.i // 3 % 2, 'i')

@gif(66)
def magic(f):
    "Nothing up my sleeve."
    f.rover(-7, 0, f.st(0, 'happy', 18, 'flat', 30, 'wide', 44, 'dizzy', 60, 'happy'), arm=f.st(0, 'up', 10, (29, 15), 20, (29, 18), 30, (29, 14), 46, 'rest', 60, 'up'), cam=1)
    hat = lambda x, y: (f.rect(x, y, 9, 1, 'A'), f.rect(x + 1, y + 1, 7, 6, 'k'), f.rect(x + 1, y + 2, 7, 1, 'r'))
    if f.on(2, 10): f.line(21, 11, 25, 7, 'k'); f.px(25, 7, 'w'); f.spr(26, 5, SPARK) if f.i % 4 < 2 else None
    if f.on(24, 60):
        y = f.k(24, 21, 32, 13, 46, 13, 52, 13, 59, 21)
        f.mini(23, y)
    hat(22, 21)
    if f.on(38, 52): z = f.k(38, 13, 43, 7); f.px(24, z, 'm'); f.spr(24, z - 1, ['.m.', 'oko', 't.t']); f.spr(28, 6, SPARK) if f.i % 4 < 2 else None

@gif(60)
def cuckoo(f):
    "Cuckoo."
    f.rover(-6, 0, f.st(0, 'shut', 16, 'wide', 34, 'angry', 46, 'shut'), arm=f.st(0, 'rest', 36, (27, 11), 40, 'rest'))
    if f.i < 16: f.text(18 + f.i // 4 % 2, 10 - f.i // 2, 'Z', 'w')
    f.spr(20, 0, ['.....N.....', '....NnN....', '...NnnnN...', '..NnnnnnN..', '.NnnnnnnnN.', '.nnneeennn.', '.nneeeeenn.', '.nneeeeenn.', '.nneeeeenn.', '.nnneeennn.', '.nnnnnnnnn.'])
    f.px(25, 7, 'k'); f.line(25, 7, 25 + round(2 * math.sin(f.i * .4)), 7 - round(2 * math.cos(f.i * .4)), 'k')
    f.rect(25 + round(2 * math.sin(f.i * .5)), 11, 1, 6, 's'); f.disc(25 + round(3 * math.sin(f.i * .5)), 18, 1.4, 'y')
    if f.on(16, 38):
        o = f.st(16, 1, 18, 5, 20, 3, 22, 5, 24, 3, 26, 5, 28, 3, 30, 5); f.rect(23 - o, 2, o + 1, 1, 's'); f.spr(18 - o, 0, ['.ooo', 'yoko', '.ooo'], {'y': 'y'})
        if f.i % 8 < 5: f.text(3, 25, 'CUCKOO', 'y', 'k')
    if f.on(38, 46): f.rect(22, 1, 7, 3, 'q'); f.rect(24, 0, 2, 5, 'q')

@gif(72)
def chess(f):
    "The rock has been thinking for six hours."
    f.rover(-12, 0, f.st(0, 'open', 10, 'flat', 22, 'happy', 42, 'wide', 52, 'dead', 66, 'open'), arm=f.st(0, 'rest', 14, (31, 15), 22, 'rest'), lx=1)
    f.rect(14, 20, 11, 2, 'e'); [f.rect(14 + 2 * q, 20, 1, 1, 'n') for q in range(6)]; f.rect(16, 22, 1, 6, 'n'); f.rect(22, 22, 1, 6, 'n')
    f.spr(25, 18, ['..aaaaa', '.asaaaa', 'asaaaaa', 'aaaaaaa', 'aaaaaaA', 'aaaaaaA', 'aaaaaAA', 'aaaaAAA', 'aaaAAAA', 'AAAAAAA'])
    f.rect(26, 21, 2, 1, 'k'); f.rect(30, 21, 2, 1, 'k'); f.rect(25, 20, 7, 1, 'k')
    w = f.k(0, 15, 14, 15, 20, 18, 66, 18, 71, 15); b = 23 if not f.on(42, 66) else 20
    f.rect(w, 16, 1, 4, 'w'); f.px(w - 1, 17, 'w'); f.px(w + 1, 17, 'w'); f.rect(b, 16, 1, 4, 'k'); f.px(b - 1, 17, 'k'); f.px(b + 1, 17, 'k')
    if f.on(24, 40): [f.px(26 + 2 * q, 14 - (f.i // 2 % 3 == q), 'w') for q in range(3)]
    if f.on(42, 66): f.text(10, 1, 'CHECK', 'w', 'k') if f.i < 54 else f.text(13, 1, 'MATE', 'w', 'r')

@gif(60)
def noodles(f):
    "That wasn't a noodle."
    f.k(0, 0, 40, 0)
    unplug = f.i >= 32
    f.rover(-6, 0, f.st(0, 'happy', 30, 'wide', 36, 'dead', 54, 'happy'), arm='out' if f.i < 40 else 'rest', cam=not f.on(32, 54), dish=1)
    f.spr(21, 22, ['wwwwwwwwww', '.rrrrrrrr.', '.rwrwrwrr.', '..rrrrrr..', '..wwwwww..'])
    f.spr(22, 20, ['.yeyeyye.', 'eyyeyeyey'])
    if f.i < 34:
        for y in range(18, 23): f.px(19 + round(math.sin(y + f.i * .9)) + (y - 18), y, 'y')
        f.rect(17, 18, 3, 1, 'y')
        f.i * 2 % 8
        for q in range(0, 14):
            if f.i > 12: f.px(2 + (0 if q % 2 else 1), 14 + q, 'y' if (q + f.i) % 4 else 'e')
        if f.i > 12: f.line(3, 27, 24, 30, 'y')
    if f.on(32, 54):
        y = f.k(32, 4, 36, 4, 42, 25); x = 13
        if f.i < 40: f.rect(13, f.k(32, 5, 40, 11), 4, 3, 'm'); f.px(16, f.k(32, 6, 40, 12), 'k')
        else: f.rect(13, 10, 4, 3, 'm'); f.px(16, 11, 'k')
        if f.i % 6 < 3: f.zap(17, 10, 20, 6, 'y')

@gif(64)
def boomerang(f):
    "It always comes back."
    f.rover(-6, 0, f.st(0, 'happy', 14, 'open', 24, 'flat', 36, 'shut', 42, 'dead', 58, 'happy'), arm=f.st(0, 'up', 8, 'out', 12, 'rest', 58, 'up'), ly=0)
    big = [['nnn', 'n..', 'n..'], ['nnn', '..n', '..n'], ['..n', '..n', 'nnn'], ['n..', 'n..', 'nnn']]
    if f.i < 9 or f.i >= 59: f.spr(20, 8, big[0], {'n': 'y'})
    elif f.i < 18: t = f.i - 9; f.spr(21 + t * 1.6, 8 - t * .8, big[f.i % 4], {'n': 'y'})
    elif f.on(28, 41): t = f.i - 28; f.spr(-4 + t * .7, 2 + t * .15, big[f.i % 4], {'n': 'y'})
    elif f.on(41, 59): f.spr(f.k(41, 6, 46, 1), f.k(41, 5, 43, 2, 49, 26), big[0], {'n': 'y'}); f.i < 50 and (f.spr(5, 3, SPARK), f.spr(10, 5, SPARK))
    if f.on(20, 32): f.say(20, 0, '?', tail=21)

@gif(60)
def bath(f):
    "Occupied!"
    f.rover(-1, -3, f.st(0, 'happy', 22, 'open', 30, 'wide', 50, 'happy'), wheels=0, shadow=0, arm='up' if f.on(6, 20) and f.i % 6 < 3 else 'rest')
    d = f.k(0, 0, 22, 0, 30, -13, 46, -13, 54, 0)
    if f.i >= 20: f.rect(24, 19 + d, 1, max(0, -d), 's')
    f.spr(22, 14 + d, ['.yy..', '.ykf.', 'yyy..', 'yyyy.', '.yy..'])
    if f.on(30, 46): f.rect(23, 13 + d, 3, 1, 'm'); f.rect(25, 13 + d, 1, 2, 'l')
    f.rect(3, 20, 27, 7, 'w'); f.rect(2, 19, 29, 1, 'm'); f.rect(4, 26, 25, 1, 's'); f.rect(5, 27, 2, 2, 'y'); f.rect(26, 27, 2, 2, 'y')
    rnd = random.Random(3)
    for q in range(9): f.disc(5 + q * 3, 18 - rnd.randint(0, 1) - (f.i // 5 + q) % 2, 1.2, 'e' if q % 3 else 'w')
    for q in range(3): y = (f.i + q * 7) % 18; f.ring(8 + q * 8 + math.sin(y), 16 - y, 1, 'l')

@gif(64)
def ducklings(f):
    "Mom?"
    x = f.k(0, 4, 26, 4, 34, 4, 63, 34) if f.i >= 34 else f.k(0, 20, 26, 6)
    D = ['.yy', 'yyk', 'yy.', 'f.f']
    if f.i < 34:
        f.rover(f.k(0, -24, 24, 3), 0, f.st(0, 'open', 24, 'open', 28, 'wide'), w=f.i if f.i < 24 else 0, lx=-1 if f.i > 26 else 0)
        for q in range(3): None
        for q in range(4): f.spr(f.k(0, -20, 24, 7) - 1 - q * 5, 25 - (f.i // 2 + q) % 2, D)
    else:
        g = f.i - 34
        f.rover(3 + g if g < 40 else 0, 0, 'heart', w=f.i, arm='up' if g < 6 else 'rest')
        for q in range(4): f.spr(6 - q * 5 + g * 1.1, 25 - (f.i // 2 + q) % 2, D)
        if g > 4: f.spr(12 + g, 4 - g // 8, HEART)

@gif(66, night=True)
def nessie(f):
    "Nothing to see here."
    y = f.k(0, 0, 10, 0, 22, 15, 40, 15, 46, 0)
    look = f.on(8, 42)
    f.rect(16, 25, 16, 6, '1c3c6e'); f.rect(18, 24, 14, 1, '3c78b4'); [f.px((17 + q * 5 + f.i // 4) % 15 + 17, 27 + q % 2 * 2, 'l') for q in range(3)]
    if y:
        f.rect(26, 26 - y, 2, y, 'G'); f.rect(22, 25 - y, 6, 3, 'G'); f.px(23, 26 - y, 'w'); f.rect(26, 24 - y, 1, 1, 'g'); f.rect(28, 28 - y, 1, max(0, y - 4), 'g')
        for q in (18, 22): f.rect(q, 25 - y // 8, 3, 1 + y // 8, 'G')
        if f.on(28, 38): f.px(22, 26 - y, 'r') if f.i % 4 < 2 else None
    else:
        f.rect(26, 24, 3, 1, 'G')
    f.rover(-9, 0, f.st(0, 'open', 10, 'flat', 44, 'open'), lx=-1 if look else 1, arm='rest', hflip=False)
    if f.on(16, 20) or f.on(30, 33): f.spr(4, 3, ['.w.', 'www', '.w.'])
    if f.on(10, 40): f.rect(2, 4, 6, 4, 'k'); f.rect(3, 5, 2, 2, 'l')
    if f.on(48, 60): f.say(21, 0, '?', tail=22)

@gif(60)
def whack(f):
    "Whack-a-rover."
    ups = [(0, 12, 1), (12, 22, 0), (22, 32, 2), (32, 46, 1)]
    X = (1, 11, 21)
    f.rect(0, 17, 32, 15, '3c783c'); f.rect(0, 17, 32, 1, 'g')
    hx, hy, hit = 24, 0, False
    for a, b, h in ups:
        if f.on(a, b):
            t = f.i - a; L = b - a; u = min(6, t * 2, (L - 1 - t) * 3 if (a != 32) else 6)
            if a < 32: f.spr(X[h] + 2, 25 - u, MINI[:u])
            else: hit = False
            hx = X[h] + 2 if t > 5 else hx; hy = 14 if t in (L - 2, L - 1) and a < 32 else 4
    if f.on(32, 60):
        f.spr(13, 19, MINI); hx = f.k(32, 24, 36, 13, 44, 13); hy = 5
        if f.i > 40: None
    if f.on(32, 46): hy = f.k(32, 4, 39, 4, 41, 13, 45, 13)
    if f.on(46, 58): hy = -20
    for q, x in enumerate(X): f.rect(x, 25, 9, 2, '1e3c1e'); f.rect(x + 1, 27, 7, 1, '1e3c1e')
    if f.on(40, 58):
        f.spr(11, 21, ['oooooooo', 'ookookoo' if f.i % 4 < 2 else 'kookkook', 'uuuuuuuu', '.t.tt.t.'])
        for q in range(3): f.px(15 + 6 * math.cos(f.i * .6 + q * 2.1), 18 + 2 * math.sin(f.i * .6 + q * 2.1), 'y')
    f.rect(hx - 1, hy, 9, 5, 'r'); f.rect(hx - 1, hy, 1, 5, 'y'); f.rect(hx + 7, hy, 1, 5, 'y'); f.line(hx + 4, hy - 1, hx + 9, hy - 9, 'n')
    f.text(1, 1, '0' if f.i < 41 else '50', 'y')

@gif(60)
def jackbox(f):
    "Pop goes the rover."
    pop = f.on(26, 54)
    f.rover(-7, -3 if f.on(26, 29) else 0, f.st(0, 'open', 14, 'flat', 26, 'wide', 40, 'dead', 54, 'open'), arm='out' if f.i < 26 else 'rest')
    b = f.i % 2 if f.on(16, 26) else 0
    f.box(22, 18 + b, 10, 10, 'y', 'v'); f.spr(25, 21 + b, ['.y.', 'yyy', '.y.'])
    if f.i < 26: a = f.i * .8; f.line(21, 23, 20 + 2 * math.cos(a), 23 + 2 * math.sin(a), 's'); note(f, 24 + f.i // 4 % 3, 11 - f.i // 3 % 3, 'yic'[f.i // 4 % 3]); f.rect(22, 17 + b, 10, 1, 'y')
    if pop:
        h = [12, 15, 10, 13, 11, 12][min(5, f.i - 26)]; h = h if f.i < 50 else (54 - f.i) * 3
        for q in range(h - 5 if h > 5 else 0): f.px(26 + (q % 2) * 2 - 0, 17 - q, 's'); f.px(27, 17 - q, 's')
        f.mini(24, 18 - h); f.rect(20, 16, 2, 2, 'y')

@gif(66)
def wig(f):
    "It looks better on the rock."
    f.spr(22, 21, ['..aaaaa.', '.asaaaaA', 'asaaaaaA', 'aakakaaA', 'aaaaaaAA', 'aaaaaAAA', 'AAAAAAAA'])
    fly = f.on(30, 38); on = f.i < 30
    f.rover(-6, 0, f.st(0, 'open', 6, 'happy', 30, 'wide', 40, 'flat', 46, 'heart', 60, 'open'), arm='up' if f.on(8, 22) else 'rest', lx=1 if f.i > 38 else 0)
    W = ['...yyyyyyyyyy...', '..yyYyyyyyYyyy..', '.yyyyyyYyyyyyyy.', '.yy..........yy.', 'yyy..........yyy', 'yY............Yy', 'yy............yy']
    if f.on(4, 30): f.spr(3, 11 if f.i > 8 else f.k(4, -6, 8, 11), W)
    if fly: t = f.i - 30; f.spr(4 + t * 2.2, 9 - 3 * math.sin(t * .4), ['..yyyy.', '.yyYyyy', 'yyyyyYy']); [f.rect(t * 4 - q * 5, 6 + q * 4, 5, 1, 'e') for q in range(3)]
    if f.i >= 38 and f.i < 62:
        f.spr(20, 18, ['...yyyyyy...', '..yyYyyyyy..', '.yyyyyyyYyy.', '.yy......yy.', '.yy......yy.', 'yY........Yy', 'yy........yy'])
        if f.on(44, 60): f.px(27, 25, 'r'); f.spr(28, 8 - (f.i - 44) // 4, HEART)

@gif(66)
def mustache(f):
    "The perfect disguise."
    f.rover(-7, 0, f.st(0, 'open', 14, 'flat', 40, 'happy', 48, 'wide', 60, 'open'))
    if f.on(6, 56):
        y = 18 if f.i < 46 else f.k(46, 18, 50, 28)
        f.spr(3, y, ['.kkk..kkk.', 'kkkkkkkkkk', 'k..k..k..k'] if y < 24 else ['kkkk.kkkk'])
        if f.i < 46: f.rect(5, 13, 4, 1, 'k'); f.rect(12, 13, 4, 1, 'k')
    x = f.k(0, 33, 12, 33, 20, 21, 52, 21, 60, 33); f.drone(x, 9)
    if x < 30: f.rect(x + 3, 8, 3, 1, 'b')
    if f.on(20, 28): f.say(18, 0, 'ID?', tail=26)
    if f.on(30, 44): f.say(17, 0, 'SIR', 'k', tail=26)
    if f.on(50, 58): f.say(22, 0, '!', 'w', 'r', 26)

@gif(70)
def box(f):
    "Just a box."
    look = f.on(20, 34); x = f.k(0, -18, 18, 0, 36, 0, 54, 18, 69, 34)
    f.drone(20, 3, body={'l': 'l'})
    18 if f.i // 10 % 2 else 24
    if look or f.i % 20 < 10:
        for q in range(19): f.rect((x + 9 if look else 24) - q // 3 + (24 - (x + 9 if look else 24)) * (1 - q / 19), 9 + q, 2 + q * 2 // 3, 1, 'y', .25)
    mv = not f.on(18, 36)
    y = 13 - (f.i % 4 < 2 if mv else 0) * 2
    if mv: [f.wheel(x + c, 25, f.i) for c in (4, 9, 14)]
    f.rect(x, y, 19, 28 - y - (3 if mv else 0), 'q'); f.rect(x, y, 19, 1, 'e'); f.rect(x + 8, y, 3, 15 - (3 if mv else 0), 'e', .5); f.rect(x, y, 1, 14, 'n')
    f.rect(x + 13, y + 4, 4, 2, 'k')
    if f.i % 14 > 1: f.px(x + 14, y + 4, 'w'); f.px(x + 16, y + 4, 'w')
    if f.on(18, 26): f.text(15, 1, '!', 'r')
    if f.on(26, 36): f.text(13, 1, '...', 'w')

@gif(66, night=True)
def tentacle(f):
    "It just wanted a high five."
    f.rect(21, 27, 10, 2, '140810'); f.rect(22, 26, 8, 4, '140810')
    f.rover(-7, 0, f.st(0, 'open', 12, 'wide', 32, 'flat', 38, 'happy', 58, 'open'), arm=f.st(0, 'rest', 36, (28, 11), 50, 'rest'), ly=0)
    h = f.k(0, 0, 8, 0, 20, 20, 52, 20, 62, 0)
    for q in range(h):
        sw = math.sin(f.i * .3 + q * .28) * (q / 9) * (0 if f.on(38, 50) else 1)
        x = 25 + sw - (max(0, q - 12) * .35 if f.on(34, 50) else 0); w = 4 - q // 7
        f.rect(x, 27 - q, w, 1, 'v'); f.px(x, 27 - q, 'V'); q % 3 == 0 and f.px(x + w - 1, 27 - q, 'i')
    if f.on(38, 46): f.spr(21, 5, SPARK); f.spr(24, 3, ['y.y', '...', 'y.y']); f.text(1, 0, 'CLAP!' if f.i > 39 else 'CLAP', 'y', 'k')

@gif(60, night=True)
def pole(f):
    "Never touch a frozen pole."
    f.rect(27, 4, 2, 24, 'l'); f.px(27, 8, 'w'); f.px(28, 15, 'w'); f.rect(26, 3, 4, 2, 'w'); f.rect(25, 27, 6, 2, 'w')
    st = f.on(12, 46); p = f.on(18, 46)
    x = -7 - (f.k(18, 0, 22, 4, 24, 0, 28, 5, 30, 0, 38, 6, 46, 6) if p else 0)
    if f.i >= 46: x = f.k(46, -13, 52, -7)
    hx = 26 - x if st else 26
    f.rover(x, 0, f.st(0, 'open', 14, 'wide', 18, 'angry', 38, 'angry', 46, 'dead', 56, 'open'), arm=(hx, 15) if st else 'rest', w=f.i if p else 0)
    if f.i >= 46 and f.i < 58: f.rect(25, 15, 2, 2, 'o'); f.px(24, 15, 'u')
    if f.on(18, 38): f.sweat(-6)
    if st: f.rect(25, 14, 1, 4, 'c', .6)

@gif(66)
def tan(f):
    "Factor zero."
    red = f.kf(0, 0, 10, 0, 34, 1, 56, 1, 62, 0); g = f.on(4, 40)
    c = tuple(rgb('o') * (1 - red) + rgb('d8202c') * red)
    f.rover(-4, 0, f.st(0, 'open', 40, 'wide', 48, 'sad', 60, 'open'), body=c, arm=f.st(0, 'rest', 38, 'up', 44, 'rest'))
    for q in range(8): a = q * .785 + f.i * .1; f.line(25 + 4 * math.cos(a), 5 + 4 * math.sin(a), 25 + 6 * math.cos(a), 5 + 6 * math.sin(a), 'y')
    if g: f.rect(8, 14, 6, 3, 'k'); f.rect(15, 14, 6, 3, 'k'); f.rect(5, 14, 16, 1, 'k'); f.px(9, 15, 'w'); f.px(16, 15, 'w')
    elif f.i >= 40 and red > .5:
        f.rect(8, 14, 6, 3, 'h'); f.rect(15, 14, 6, 3, 'h'); f.rect(5, 14, 16, 1, 'h')
        for x in (10, 16): f.rect(x, 14, 2, 3, 'k')
        f.rect(22, 11, 6, 3, 'k') if f.i < 54 else None
    if red > .6:
        for q in range(3): f.px(6 + q * 6 + round(math.sin(f.i * .8 + q)), 11 - (f.i + q * 3) % 8, 's')

@gif(68)
def gps(f):
    "Recalculating."
    f.i // 14
    x = f.k(0, -8, 14, 8, 28, -8, 42, 8, 50, 8, 56, 0) if f.i < 56 else f.k(56, 0, 67, -8)
    f.rover(x, 0, f.st(0, 'open', 14, 'flat', 28, 'angry', 42, 'dizzy', 60, 'open'), w=f.i, hflip=f.on(14, 28) or f.i > 56, lx=0)
    t = f.st(0, 'RIGHT', 14, 'LEFT', 28, 'RIGHT', 42, 'JUMP', 57, 'LEFT')
    f.rect(0, 0, 32, 8, '143c78'); f.text(1 if len(t) > 4 else 3, 2, t, 'w')
    if t == 'RIGHT': f.spr(26, 1, ['..w..', '..ww.', 'wwwww', '..ww.', '..w..'])
    elif t == 'LEFT': f.spr(26, 1, ['..w..', '.ww..', 'wwwww', '.ww..', '..w..'])
    else: f.spr(26, 1, ['..w..', '.www.', 'wwwww', '..w..', '..w..'])

@gif(64)
def train(f):
    "Please wait for the express."
    b = f.kf(0, 0, 8, 0, 14, 1, 52, 1, 58, 0)
    f.rover(-9, 0, f.st(0, 'open', 14, 'wide', 24, 'flat', 40, 'flat', 58, 'open'), lx=1)
    f.rect(0, 28, 32, 1, 's'); [f.rect(q, 29, 2, 1, 'N') for q in range(0, 32, 4)]
    x = 36 - (f.i - 16) * 1.3
    if f.i > 14:
        f.spr(x, 24, ['..t.', '.rrt', 'krrr', 't.t.'][:4]); f.spr(x + 5, 25, ['bbb', 'bbb', 't.t']); f.spr(x + 9, 25, ['ggg', 'ggg', 't.t'])
        for q in range(3): f.px(x + 2 + q * 2, 22 - q - f.i % 2, 'w')
        if f.on(20, 36): f.text(17, 2, 'TOOT', 'w', 'k')
    f.rect(22, 11, 1, 17, 'w'); f.disc(22, 9, 1.4, 'r' if b and f.i % 4 < 2 else 'R')
    for q in range(10): f.px(22 - q * b * .9, 20 - q * (1 - b), 'r' if q // 2 % 2 else 'w')

@gif(64)
def tug(f):
    "Mind the muscle."
    d = f.k(0, 0, 12, 0, 22, -1, 26, 1, 34, 0, 42, 22, 48, 40)
    if f.i < 48:
        f.rover(-9 + d, 0, f.st(0, 'happy', 14, 'angry', 26, 'wide', 34, 'dead'), arm='out', w=f.i if f.i > 12 else 0)
        f.sweat(-9 + d) if f.i > 14 else None
        if f.i > 34: f.dust(4 + d, 27, (f.i - 34) % 8)
    else: f.rover(f.k(48, -34, 60, -9), 0, f.st(48, 'sad', 60, 'happy'), arm='out', w=f.i)
    d = d if f.i < 48 else 0; x = 27 + min(d, 12)
    if f.i < 48 or f.i > 60: f.line(20 + d, 16, x + 1, 24, 'e')
    j = f.i // 2 % 2 if f.on(12, 44) else 0
    f.spr(x, 23, ['....', 'k.k.', 'kkkk', 'k.kk'] if not j else ['k...', '.kk.', 'kkkk', '.kk.']); f.px(x + 1, 22, 'r')

@gif(66)
def portal(f):
    "Tag yourself."
    poke = f.on(18, 24) or f.on(30, 36)
    f.rover(-3, 0, f.st(0, 'open', 12, 'happy', 20, 'wide', 38, 'angry', 46, 'wide', 60, 'open'), arm='out' if f.on(12, 40) else 'rest', lx=-1 if f.on(20, 30) or f.on(36, 46) else 0, shadow=1)
    o = f.k(0, 0, 6, 0, 10, 6, 52, 6, 58, 0)
    if o:
        for x, c in ((27, 'f'), (1, 'l')):
            for y in range(-o, o + 1): w = 2.4 * math.sqrt(max(0, 1 - (y / (o + .5)) ** 2)); f.rect(x + 1 - w, 16 + y, 2 * w + 1, 1, c); f.rect(x + 1 - w + 1, 16 + y, 2 * w - 1, 1, 'k')
        if f.on(12, 40): f.rect(24, 15, 4, 2, 'o'); L = 4 if poke else 2; f.rect(1, 15, L, 2, 'h')
    if poke: f.spr(4, 11, ['y.y', '.y.'])

@gif(64)
def shadow(f):
    "Mine never listens either."
    f.rect(0, 14, 32, 1, 'e07c48')
    for y in range(15, 32): f.a[y] = rgb('a44a2a') * (1 - (y - 15) / 60)
    a2 = f.a.copy(); f.rover(-1, -8, f.st(0, 'open', 8, 'happy', 22, 'open', 30, 'wide', 56, 'open'), arm=f.st(0, 'rest', 8, 'up', 20, 'rest'), ly=1 if f.on(22, 56) else 0, shadow=0)
    dance = f.on(24, 52); s = (f.i // 3 % 2) * 2 - 1 if dance else 0; K = '3c1a1c'
    f.rect(8 + s, 21, 16, 7, K); f.rect(6 + s, 23, 20, 2, K); [f.rect(10 + 5 * q, 20, 3, 1, K) for q in range(3)]
    f.rect(20 + 2 * s, 28, 1, 3, K); f.rect(19 + 2 * s, 30, 4, 2, K); f.rect(10 + 2 * s, 29, 5, 1, K); f.px(12 + s, 28, K)
    if f.on(10, 22): f.rect(25, 25, 2, 4, K)
    if dance: f.rect(4 + s if s > 0 else 26, 20 if f.i % 6 < 3 else 25, 2, 4, K); f.rect(26 if s > 0 else 4, 25, 2, 4, K); note(f, 1, 17 + f.i // 3 % 2, 'y'); note(f, 28, 18 - f.i // 3 % 2, 'c')
    if f.on(40, 50): f.rect(12, 23, 2, 1, 'e'); f.rect(18, 23, 2, 1, 'e'); f.rect(13, 26, 6, 1, 'e')

@gif(60)
def cactus(f):
    "Free hugs."
    hug = f.on(18, 28); x = f.k(0, -8, 8, -8, 18, 1, 28, 1, 32, -8)
    G = ['...gg...', '..gGgg..', '..gggG..', 'g.gGgg..', 'g.gggg.g', 'gggGgg.g', '..gggggg', '..gGgg..', '..gggG..', '..gggg..', '..gGgg..']
    f.spr(22, 17, G)
    f.rover(x, 0, f.st(0, 'happy', 20, 'wide', 30, 'dead', 52, 'happy'), arm=(28, 16) if f.i < 28 else 'rest', w=f.i if f.on(8, 32) else 0)
    if hug: f.spr(22, 17, [r for r in G]); f.rect(21, 20, 4, 2, 'o')
    if f.on(10, 18): f.spr(24, 8, HEART)
    if f.on(28, 52): [f.line(3 + q * 3 + 0, 12 + q % 2 * 4, 2 + q * 3, 11 + q % 2 * 4, 'g') for q in range(6)]
    if f.on(22, 34): f.text(14, 1, 'OW!', 'w', 'r')
    if f.on(36, 50): f.px(25, 21, 'k'); f.px(27, 21, 'k'); f.px(24, 22 + (f.i - 36) // 4, 'l'); f.text(20, 8, 'SRY', 'g')

@gif(64)
def mirror(f):
    "One of you blinked."
    f.box(17, 3, 15, 26, 'y', '7ab4d2')
    keep = f.a.copy()
    f.rover(11, 0, f.st(0, 'open', 10, 'happy', 18, 'open', 28, 'wink', 34, 'open', 46, 'happy'), hflip=True, shadow=0, arm=f.st(0, 'rest', 8, 'up', 16, 'rest', 48, 'up', 56, 'rest'))
    m = np.zeros((32, 32), bool); m[4:28, 18:31] = True; f.a[~m] = keep[~m]; f.a[m] = f.a[m] * .8 + rgb('c8f0ff') * .2
    f.rover(-12, 0, f.st(0, 'open', 10, 'happy', 18, 'open', 30, 'wide', 38, 'flat', 56, 'open'), arm=f.st(0, 'rest', 8, 'up', 16, 'rest'), lx=1)
    if f.on(38, 46): f.say(4, 0, '???', tail=9)

@gif(56, night=True)
def moonwalk(f):
    "Annie, are you OK?"
    x = f.k(0, 8, 34, -10, 38, -10, 44, -10, 55, 8)
    f.rect(0, 21, 32, 11, '241c3c'); [f.rect(q * 8 + (r % 2) * 4, 21 + r * 3, 4, 3, 'viclyg'[(q + r + f.i // 6) % 6], .6) for q in range(4) for r in range(4)]
    for r in range(28): f.rect(x + 16 - r // 3, r, 2 + r * 2 // 3, 1, 'w', .14)
    spin = f.on(36, 44)
    f.rover(x, -2 if spin else 0, f.st(0, 'flat', 36, 'star', 44, 'happy'), w=-f.i, hflip=spin and f.i % 4 < 2, arm='up' if spin or f.i % 8 < 4 else 'rest', cam=1)
    hx = x + (19 if not (spin and f.i % 4 < 2) else 8)
    f.rect(hx - 1, 3 - 2 * spin, 6, 1, 'k'); f.rect(hx, 0 - spin, 4, 3, 'k'); f.rect(hx, 2 - 2 * spin, 4, 1, 'w')
    if spin: f.text(18, 1, 'HEE', 'w')

@gif(48, night=True)
def dj(f):
    "Its own turntables."
    f.rect(0, 0, 32, 20, 'viclrg'[f.i // 8 % 6], .22)
    b = f.i % 8 < 3
    f.rover(-1, -b * 1, 'flat' if f.i % 24 > 5 else 'happy', arm='up' if f.i % 16 < 8 else 'rest', wheels=0, shadow=0)
    f.rect(5, 13 - b, 2, 5, 'k'); f.rect(24, 13 - b, 2, 5, 'k'); f.rect(6, 11 - b, 19, 1, 'k')
    f.rect(1, 20, 30, 10, 'A'); f.rect(1, 20, 30, 1, 's')
    d = f.i * (1 if f.i % 24 < 16 else -2)
    for x in (7, 24):
        f.disc(x, 25, 4, 'k'); f.disc(x, 25, 1, 'r'); a = d * .5; f.line(x + 2 * math.cos(a), 25 + 2 * math.sin(a), x + 4 * math.cos(a), 25 + 4 * math.sin(a), 's')
    for q in range(5): h = 1 + int(3 * abs(math.sin(f.i * .7 + q * 1.3))); f.rect(13 + q, 28 - h, 1, h, 'gggyr'[h])
    note(f, 1, 4 + b, 'c'); note(f, 28, 9 - b, 'y')

@gif(62, night=True)
def opera(f):
    "The high note."
    hi = f.on(20, 34)
    f.rect(0, 0, 4, 28, 'R'); f.rect(28, 0, 4, 28, 'R'); f.rect(0, 0, 32, 3, 'r'); [f.rect(q, 3, 3, 1, 'y') for q in range(1, 32, 4)]
    j = f.i % 2 if hi else 0
    f.rover(-3 + j, 0, f.st(0, 'shut', 20, 'shut', 34, 'wide', 40, 'dead', 56, 'shut'), arm='out' if f.i < 36 else 'rest', lens='l' if f.i < 34 or f.i > 55 else 'k')
    o = 0 if f.i > 36 and f.i < 56 else 3 if hi else 1 + f.i // 4 % 2
    if o: f.disc(14, 18, o - .5, 'k')
    if f.i < 34:
        for q in range(3): note(f, 23 + q * 2 - f.i % 3, 11 - q * 3 - (f.i // 2 + q) % 2, 'yci'[q])
    if hi:
        for r in range(3): f.ring(14, 18, 5 + r * 4 + f.i % 4, 'w') if f.i % 2 else None
    if f.on(34, 42):
        rnd = random.Random(2)
        for q in range(12): t = f.i - 33; f.px(18 + rnd.uniform(-1.5, 1.8) * t, 5 + rnd.uniform(-1, .6) * t + .25 * t * t, 'lwc'[q % 3])
    if f.on(42, 56): [f.spr(6 + (q * 7) % 20, 24 + q % 3, ['r', 'g']) for q in range(6)]; f.text(6, 6, 'BRAVO', 'y', 'k')

@gif(70)
def vacuum(f):
    "It cleans everything."
    x = f.k(0, 34, 8, 24, 20, 24, 28, 22, 34, 22, 56, 22)
    s = f.kf(0, 0, 10, 0, 30, 1, 44, 1, 50, 1, 60, 1, 61, 0)
    if s:
        base = f.a.copy(); cut = 28 - s * 34
        for y in range(32):
            if y < 28 and y > cut - 0: f.a[y] = rgb('w')
        edge = [(q, cut + 2 * math.sin(q * .9 + f.i)) for q in range(32)]
        for q, e in edge: f.a[max(0, int(e)):28, q] = rgb('f0f0f5')
        if s > .3: f.a[28:] = rgb('dcdce6')
        for q in range(10): t = ((f.i + q * 3) % 12) / 12; f.px(27 + (q * 9 % 32 - 27) * (1 - t), 25 + (max(cut, 0) - 25) * (1 - t), ['b4503c', '6a2a38', '3a1433', '9c4228'][q % 4]) if f.i < 50 else None
    if f.i < 56 or f.i > 61: f.rover(-7, 0, f.st(0, 'open', 12, 'happy', 22, 'wide', 46, 'flat', 61, 'open'), shadow=s < .3)
    if f.i < 61:
        vx = x if f.i < 48 else f.k(48, 22, 54, 10)
        f.rect(vx, 25, 10, 3, 'k'); f.rect(vx + 1, 24, 8, 1, 'A'); f.px(vx + 4, 25, 'g' if f.i % 4 < 2 else 'G')
        if f.on(56, 61): f.rect(3, 23, 16, 1, 'f0f0f5'); f.text(6, 10, 'CLEAN', 'g')

@gif(60)
def socks(f):
    "Six wheels. Five socks."
    f.line(17, 4, 31, 6, 'w')
    for q in range(5):
        x = 18 + q * 3; c = 'rcygi'[q]; f.spr(x, 5 + q // 3, ['w@', '@@', 'w@', '@@', '@.'], {'@': c})
    f.rover(-6, 0, f.st(0, 'happy', 12, 'open', 24, 'flat', 36, 'angry', 52, 'happy'), arm='rest', lx=1 if f.i > 12 else 0)
    n = min(6, 1 + (f.i - 12) // 3) if f.on(12, 34) else 0
    if n: f.text(24, 14, str(min(n, 5)), 'w', 'k'); n == 6 and f.text(28, 14, '?', 'r')
    x = f.k(0, 40, 32, 40, 40, 24, 58, -4)
    if f.on(33, 60): f.spr(x + 1, 24, ['.rr..', '.ww..', 'krrrr'], {}); [f.px(x + q + f.i % 2, 27, 'k') for q in (0, 2, 4)]; f.px(x - 1, 26, 'k')
    if f.on(38, 50): f.text(18, 14, 'HEY!', 'w', 'r')

# ---- characters ----------------------------------------------------------------
@gif(64, night=True)
def ninja(f):
    "Vanished without a trace."
    f.rover(-1, 0, f.st(0, 'angry', 34, 'open', 40, 'wide', 56, 'angry'), arm='up' if f.on(8, 14) else 'rest', lx=0)
    f.rect(8, 13, 16, 2, 'k'); f.rect(8, 17, 16, 2, 'k'); f.rect(6, 13, 2, 1, 'r'); f.rect(4 + f.i // 3 % 2, 14, 3, 1, 'r'); f.rect(8, 13, 16, 1, 'r')
    if f.on(14, 40):
        r = f.kf(14, 0, 18, 1, 30, 1, 38, 0)
        for q, (x, y, z) in enumerate(((8, 22, 6), (16, 18, 8), (24, 22, 6), (12, 12, 6), (20, 11, 6), (16, 26, 6), (17, 5, 4))): f.disc(x + math.sin(f.i * .4 + q), y, z * r, 'm' if q % 2 else 's') if r > .1 else None
    if f.on(14, 20): f.text(8, 1, 'POOF', 'w')
    if f.on(42, 54): f.say(20, 0, '...', tail=21); f.sweat(2)

@gif(66)
def mime(f):
    "Committed to the bit."
    f.rover(-7, 0, f.st(0, 'open', 26, 'happy', 40, 'wide', 50, 'happy', 60, 'open'), body='f0f0f0', arm=f.st(0, (28, 11), 5, (28, 16), 10, (28, 13), 15, (28, 18), 20, (28, 11), 26, 'rest', 48, 'up'))
    [f.rect(3, y, 16, 1, 'k') for y in (17, 19)]
    f.disc(5, 13, 1, 'k'); f.rect(3, 12, 6, 1, 'k'); f.px(5, 17, 'r'); f.px(17, 17, 'r')
    x = f.kf(0, 34, 26, 34, 36, 22, 37, 22, 41, 25, 60, 25, 65, 34); y = f.k(0, 9, 37, 9, 38, 10, 46, 21, 58, 21, 65, 9)
    f.drone(x, y, flip=0)
    if f.on(36, 42): f.rect(21, 4, 1, 20, 'c'); f.line(21, 12, 24, 8, 'w'); f.line(21, 12, 24, 17, 'w'); f.text(23, 1, '!', 'r')
    if f.on(42, 58): [f.px(29 + 3 * math.cos(f.i * .7 + q * 2), 18 + math.sin(f.i * .7 + q * 2), 'y') for q in range(3)]

@gif(72, night=True)
def yoga(f):
    "Inner peace, interrupted."
    y = f.k(0, 0, 8, 0, 30, -7, 46, -7, 50, 0) + (round(math.sin(f.i * .4)) if f.on(30, 46) else 0)
    if f.on(12, 46): f.disc(16, 16 + y, 13, 'v', .22); f.disc(16, 16 + y, 11, 'y', .12)
    f.rect(5, 28, 22, 1, 'v')
    f.rover(0, y, f.st(0, 'open', 6, 'shut', 44, 'wide', 50, 'dead', 64, 'open'), arm='out' if f.on(6, 46) else 'rest', shadow=1)
    if f.on(10, 40): f.text(1 + f.i // 6 % 2, 2, 'OM', 'e')
    if f.on(40, 60): j = f.i % 2 if f.i < 52 else 0; f.box(25 + j, 1, 6, 9, 'k', 'l'); f.text(27 + j, 3, '1', 'r'); f.i < 48 and f.text(1, 1, 'BZZ', 'y')

@gif(60)
def spa(f):
    "Me time."
    ate = f.i >= 30
    f.rover(-6, 0, f.st(0, 'shut', 34, 'wink', 42, 'wide', 54, 'shut'), arm='rest')
    f.rect(3, 11, 16, 3, 'w'); f.rect(3, 13, 16, 1, 's')
    for q, x in enumerate((8, 14)):
        if (q == 1 and f.on(24, 54)) or (q == 0 and f.on(38, 54)): continue
        f.disc(x + 1, 16, 2, 'G'); f.disc(x + 1, 16, 1, 'b4f08c')
    f.rect(4, 19, 14, 1, '96dc96')
    x = f.kf(0, 34, 14, 34, 22, 12, 24, 12, 28, 21, 33, 21, 38, 6, 42, 22, 50, 22, 58, 34); y = f.k(0, 4, 22, 9, 28, 9, 38, 9, 42, 9, 58, 4)
    f.drone(x, y)
    if f.on(24, 30) or f.on(38, 44): f.disc(x + 4, y + 7, 1.5, 'b4f08c')
    if f.on(30, 36) or f.on(44, 52): f.text(17, 0, 'NOM', 'g', 'k')

@gif(48)
def recursion(f):
    "See: recursion."
    2 ** (f.i / 48)
    base = scenery(False)
    f.a = base; f.rover(-9, 0, 'open', lx=1, arm='rest')
    def screen(a):
        a = a.copy(); f.a = a; f.box(16, 6, 16, 16, 'k', 'a'); f.rect(23, 22, 2, 5, 'k'); f.rect(20, 27, 8, 1, 'k'); return f.a
    img = screen(f.a)
    for _ in range(5):
        sm = img.reshape(16, 2, 16, 2, 3)[:, f.i % 2 * 0, :, 0][1:15, 1:15]; sm = img[np.ix_(np.linspace(0, 31, 14).astype(int), np.linspace(0, 31, 14).astype(int))]
        img[7:21, 17:31] = sm
    # endless zoom into the screen
    s = (14 / 32) ** (f.i / 48); cx, cy = 17 * (1 - s) / (1 - 14 / 32), 7 * (1 - s) / (1 - 14 / 32)
    yy, xx = np.mgrid[:32, :32]; sy, sx = cy + yy * s, cx + xx * s
    out = np.zeros((32, 32, 3))
    for Y in range(32):
        for X in range(32):
            u, v = sx[Y, X], sy[Y, X]
            for _ in range(4):
                if 17 <= u < 31 and 7 <= v < 21: u = (u - 17) * 32 / 14; v = (v - 7) * 32 / 14
                else: break
            out[Y, X] = img[min(31, int(v)), min(31, int(u))]
    f.a = out

@gif(60, night=True)
def alarm(f):
    "Five more minutes."
    ring = f.on(12, 26) or f.on(42, 54)
    j = f.i % 2 if ring else 0
    f.rover(-6, 0, f.st(0, 'shut', 14, 'flat', 28, 'shut', 42, 'wide', 48, 'angry', 56, 'shut'), arm=f.st(0, 'rest', 22, (29, 20), 27, 'rest', 48, 'up', 51, (29, 20), 55, 'rest'))
    sq = f.on(26, 30) or f.i >= 53
    if f.i < 53:
        f.disc(27 + j, 23, 4, 'r'); f.disc(27 + j, 23, 3, 'w'); f.line(27 + j, 23, 27 + j, 21, 'k'); f.line(27 + j, 23, 28 + j, 23, 'k'); f.px(23 + j, 18, 'y'); f.px(31 + j, 18, 'y'); f.px(24, 28, 'k'); f.px(30, 28, 'k')
    else: f.rect(22, 27, 10, 1, 'r'); f.px(25, 26, 'y'); f.px(29, 26, 's')
    if ring: f.text(16, 1, 'RING', 'r', 'w')
    if (f.i < 12 or f.on(29, 42)): f.text(19 + f.i // 3 % 2, 10 - f.i % 12 // 2, 'Z', 'w')

@gif(60, night=True)
def sleigh(f):
    "Budget sleigh."
    x = f.k(0, -34, 59, 36); y = round(2 * math.sin(f.i * .25))
    f.rover(x - 4, y - 4, 'happy', wheels=0, arm='up' if f.i % 8 < 4 else 'rest', shadow=0)
    f.rect(x + 3, y + 14, 21, 5, 'r'); f.rect(x + 3, y + 14, 21, 1, 'w'); f.rect(x + 2, y + 20, 24, 1, 'y'); f.px(x + 26, y + 19, 'y')
    f.rect(x + 14, y - 2, 5, 2, 'r'); f.rect(x + 13, y, 6, 1, 'w'); f.px(x + 13, y - 1, 'w')
    f.line(x + 24, y + 15, x + 32, y + 11, 'n'); f.drone(x + 31, y + 6); f.px(x + 40, y + 9, 'r'); f.px(x + 32, y + 5, 'n'); f.px(x + 38, y + 5, 'n'); f.px(x + 31, y + 4, 'n'); f.px(x + 39, y + 4, 'n')
    for q in range(4):
        t = f.i - 14 - q * 9
        if 0 <= t < 14: bx = -34 + (14 + q * 9) * 70 / 59 + 8; f.box(bx, min(24, 16 + t * 1.4), 4, 4, 'y', 'gcvi'[q])
    if x > 14: f.text(1, 2, 'HO HO' if f.i < 52 else 'HO', 'w', 'k')

@gif(60)
def rodeo(f):
    "Eight seconds. Tops."
    b = f.on(6, 38); a = f.i * .9
    dx = round(3 * math.sin(a)) if b else 0; dy = round(3 * math.cos(a * 1.3)) if b else 0
    if f.i < 38:
        f.rect(4 + dx, 19 + dy, 24, 1, 'm' if f.i % 2 else 's'); f.rect(9 + dx, 20 + dy, 14, 4, '3250d2'); f.rect(12 + dx, 24 + dy, 8, 2, 'y'); f.line(10 + dx, 24 + dy, 7 + dx, 28 + dy, 's'); f.line(21 + dx, 24 + dy, 24 + dx, 28 + dy, 's'); f.px(20 + dx, 21 + dy, 'r'); f.px(20 + dx, 22 + dy, 'w')
        f.rover(dx, -2 + dy, f.st(0, 'happy', 14, 'wide', 26, 'dizzy'), wheels=0, arm='up', shadow=0)
        f.rect(18 + dx, 1 + dy, 7, 1, 'n'); f.rect(19 + dx, -1 + dy, 5, 2, 'n')
        f.text(1, 1, f'{f.i // 6}', 'y', 'k')
    else:
        t = f.i - 38; y = f.k(38, -8, 41, -18, 47, 0, 59, 0); f.rover(f.k(38, 0, 47, -5, 59, -5) if t < 18 else -5, y, 'dead' if t < 18 else 'happy', vflip=f.on(41, 47), shadow=1)
        f.drone(f.k(38, 12, 46, 23, 59, 23), 4); f.dust(12, 27, t - 9, 12)
        if t > 9: None; f.text(21, 13, '6.9', 'y', 'k'); f.rect(24, 3, 7, 1, 'n'); f.rect(25, 1, 5, 2, 'n')

@gif(66)
def goose(f):
    "Peace was never an option."
    steal = f.i >= 30
    f.rover(-6, 0, f.st(0, 'open', 12, 'happy', 26, 'wide', 40, 'angry', 60, 'open'), dish=0 if f.on(30, 62) else 1, arm=f.st(0, 'rest', 12, 'up', 20, 'rest', 40, 'out', 56, 'rest'))
    x = f.k(0, 34, 10, 23, 24, 23, 29, 13, 31, 13, 38, 22, 46, 22, 58, 36); lung = f.on(24, 38)
    fl = f.i > 40
    G = ['ww....', 'wk....', 'ww....', '.w....', '.w....', '.wwww.', '.wwwww', '.wwwww', '..www.', '..f.f.'] if not fl else ['....ww', '....kw', '....ww', '....w.', '....w.', '.wwww.', 'wwwww.', 'wwwww.', '.www..', '.f.f..']
    y = 18 if not lung else f.k(24, 18, 29, 6, 31, 6, 38, 18)
    f.spr(x, y, G); bx = x - 1 if not fl else x + 6; f.px(bx, y + 1, 'f')
    if steal and f.i < 60: f.rect(bx - 2, y - 1, 5, 1, 'm'); f.px(bx - 1, y, 'm'); f.px(bx + 1, y, 'm')
    if f.on(14, 24) or f.on(46, 54): f.say(12, 0, 'HONK', tail=25)

@gif(64)
def chicken(f):
    "WHY did it cross?"
    f.rect(0, 23, 32, 6, 'A'); [f.rect(q, 26, 3, 1, 'y') for q in range(1, 32, 6)]
    x = f.k(0, -6, 10, 4, 18, 4, 40, 36, 63, 36)
    f.rover(-2, -4, f.st(0, 'open', 8, 'flat', 40, 'wide', 52, 'angry', 60, 'open'), lx=-1 if x < 8 else 1 if x < 30 else 0, shadow=0)
    C = ['..r..', '..wwf', 'w.wk.', 'wwww.', '.www.', '..f..']
    f.spr(x, 22 - f.i % 2 * (f.i > 18 or f.i < 10), [r.replace('k', 'k') for r in C])
    if f.on(10, 38): f.say(11, 0, 'WHY?', tail=18)
    if f.on(42, 58): f.say(5, 0, 'WHY!', 'w', 'r', 14)

@gif(60)
def slots(f):
    "Jackpot wheels."
    spin = [f.i < 14, f.i < 22, f.i < 32]
    win = f.on(34, 56)
    f.rover(-1, 0, f.st(0, 'open', 6, 'happy', 24, 'wide', 34, 'dollar', 56, 'open'), arm=f.st(0, 'up', 3, 'out', 6, 'down', 9, 'rest', 56, 'up'), wheels=1)
    for j, c in enumerate((10, 16, 22)):
        f.rect(c - 2, 22, 5, 7, 'w'); f.box(c - 3, 21, 7, 9, 'y')
        if spin[j]: k = (f.i + j * 2) % 4; f.spr(c - 1, 23, [['ggg', 'g.g', 'g..', 'rr.', 'rr.'], ['.y.', 'yyy', 'yyy', 'yyy', '.k.'], ['bbb', 'bbb', '...', 'bbb', 'bbb'], ['..v', '.v.', 'vvv', 'vvv', '.v.']][k])
        else: f.text(c - 1, 23, '7', 'r')
    if win:
        rnd = random.Random(6)
        for q in range(26):
            t = f.i - 34 - q * .5; v = rnd.uniform(-1.6, 1.6); vy = rnd.uniform(1.6, 2.8)
            if t > 0: y = 20 - vy * t + .2 * t * t; f.disc(16 + v * t, min(30, y), .8, 'y' if q % 3 else 'Y')
        if f.i % 6 < 4: f.text(5, 1, 'WIN!!'[:4], 'y', 'r')

@gif(70)
def claw(f):
    "Chosen by the claw."
    f.rect(0, 0, 32, 32, '2a1c50'); f.rect(0, 24, 32, 8, 'I'); f.rect(0, 0, 32, 2, 'i'); f.rect(0, 0, 1, 32, 'i'); f.rect(31, 0, 1, 32, 'i')
    x = f.k(0, 3, 12, 15, 40, 15, 52, 24, 58, 24, 69, 3); y = f.k(0, 5, 14, 5, 24, 15, 28, 15, 38, 5, 69, 5)
    grab = f.on(26, 44); lose = f.i >= 44
    ry = 22 if not grab else y + 7; rx = 13
    for q, c in enumerate('bgvrc'): f.disc(4 + q * 6, 27, 2.6, c); f.px(3 + q * 6, 26, 'k'); f.px(5 + q * 6, 26, 'k')
    if grab: rx = x - 2
    elif lose: rx = f.k(44, 15, 70, 15); ry = f.k(44, 12, 48, 22, 50, 20, 52, 22)
    f.spr(rx, ry, ['.m...m.', 'ooooooo', 'okoookoo'[:7], 'ooooooo', '.t.t.t.'])
    f.rect(x + 1, 2, 1, y - 2, 's'); f.rect(x - 1, y, 5, 2, 'm')
    if grab: f.line(x - 2, y + 2, x - 2, y + 7, 's'); f.line(x + 4, y + 2, x + 4, y + 7, 's')
    else: f.line(x - 1, y + 2, x - 3, y + 5, 's'); f.line(x + 3, y + 2, x + 5, y + 5, 's')
    if f.on(46, 60): f.text(3, 9, 'AGAIN' if f.i % 8 < 5 else ' ', 'y')
    if f.on(26, 40): f.text(1, 9, 'OOH', 'w') if x > 12 else None

@gif(62)
def spicy(f):
    "One tiny pepper."
    red = f.kf(0, 0, 14, 0, 26, 1, 46, 1, 54, 0)
    c = tuple(rgb('o') * (1 - red) + rgb('ff2010') * red)
    ex = f.on(28, 46)
    f.rover(-6 - (f.i % 2 if ex else 0), 0, f.st(0, 'happy', 12, 'shut', 16, 'open', 20, 'wide', 28, 'dizzy', 48, 'dead', 58, 'happy'), body=c, arm=f.st(0, 'out', 8, 'up', 14, 'rest', 58, 'out'))
    if f.i < 12 or f.i >= 58: py = 11 if not f.on(8, 12) else 7; f.spr(23, py, ['g..', 'rr.', '.rr', '..r'])
    if ex:
        rnd = random.Random(f.i)
        for q in range(13): h = 1 + q * .35; [f.px(19 + q, 17 + rnd.uniform(-h, h), 'yfr'[min(2, abs(int(rnd.gauss(0, 1.2))))]) for _ in range(5 + q // 2)]
        [f.px(4 + q * 4, 11 - (f.i + q * 2) % 6, 's') for q in range(4)]
    if f.on(22, 28): f.sweat(-5); f.text(20, 2, 'H O T'[:0] or 'HOT', 'r', 'w')

@gif(64, night=True)
def sheep(f):
    "Counting on the sheep."
    f.rover(-9, 0, f.st(0, 'flat', 44, 'flat', 50, 'sad', 60, 'flat'))
    f.rect(23, 21, 1, 7, 'e'); f.rect(27, 21, 1, 7, 'e'); f.rect(21, 22, 9, 1, 'e'); f.rect(21, 25, 9, 1, 'e')
    S = ['.wwww.', 'kkwwww', 'kkwwww', '.wwww.', '.k..k.']
    for q in range(3):
        t = f.i - q * 12
        if q < 2 and 0 <= t < 16: u = t / 16; f.spr(32 - 18 * u, 23 - 13 * math.sin(math.pi * u), S)
        if q == 2 and t >= 0:
            u = min(8, t) / 16; f.spr(32 - 18 * u, 23 - 13 * math.sin(math.pi * u) + (3 if t > 8 else 0) - 0, S if t < 8 else ['.wwww.', 'wwwwww', 'kkwwww', 'kkwwww', '......'])
    n = 0 if f.i < 8 else 1 if f.i < 20 else 2
    f.text(1, 1, str(n) if f.i < 34 else '2.5', 'y', 'k')
    if f.i > 34: f.text(27 - f.i // 4 % 2, 7 - (f.i - 34) % 10 // 2, 'Z', 'l')

@gif(68)
def worm(f):
    "Dune. But fun-sized."
    q = f.on(16, 36); j = f.i % 2 if q else 0
    if q: f.a = np.roll(f.a, j, 0)
    f.rover(-7, j, f.st(0, 'open', 8, 'flat', 16, 'wide', 40, 'flat', 46, 'heart', 62, 'open'), arm='rest', ly=1 if f.i > 40 and f.i < 62 else 0)
    if f.i < 14: y = f.i // 2 % 2 * 2; f.rect(25, 18 + y, 3, 7, 's'); f.rect(24, 17 + y, 5, 1, 'm')
    if q: r = (f.i - 16) // 3; [f.rect(24 - r + k * (2 * r) / 6, 27 - (k * 7 + f.i) % 3, 2, 2, 'd98a56') for k in range(7)]; f.text(19, 1, 'RUN', 'w', 'r')
    if f.on(38, 64):
        h = f.k(38, 0, 42, 5, 58, 5, 63, 0); wob = round(math.sin(f.i * .5))
        f.rect(25, 28 - h, 2, h, 'q'); h > 3 and (f.rect(24 + wob, 26 - h, 4, 2, 'q'), f.px(25 + wob, 26 - h, 'k'), f.px(27 + wob, 26 - h, 'k'))
        f.disc(25, 28, 1.5, 'd98a56')
        if f.on(44, 56): f.text(24, 15, 'HI', 'w')

@gif(66)
def sword(f):
    "Whoso pulleth out this sword."
    f.k(0, 0, 32, 0, 37, -4, 41, 0)
    pull = f.on(8, 30); out = f.i >= 32 and f.i < 62
    f.rover(-7, 0, f.st(0, 'open', 8, 'angry', 32, 'star', 44, 'wide', 50, 'flat', 62, 'open'), arm=f.st(0, 'rest', 8, (31, 13), 32, (30, 9), 60, 'rest'))
    if pull: f.sweat(-6);
    f.spr(20, 22, ['..aaaaaaa.', '.asaaaaaaA', 'asaaaaaaaA', 'aaaaaaaaAA', 'aaaaaaaAAA', 'AAAAAAAAAA'])
    j = f.i % 2 if pull else 0
    if not out:
        f.rect(24, 13 - j, 2, 3, 'n'); f.rect(22, 16 - j, 6, 1, 'y'); f.rect(24, 17 - j, 2, 6 + j, 'm'); f.px(24, 12 - j, 'y')
        if f.i < 8: None; f.spr(27, 13, SPARK)
    else:
        f.rect(24, 8, 6, 5, 'i' if f.i < 90 else 'r'); f.rect(24, 3, 6, 6, 'i'); f.rect(25, 2, 4, 1, 'i'); f.rect(25, 3, 1, 8, 'w'); f.rect(26, 13, 2, 3, 'e'); f.rect(24, 13, 2, 1, 'o')
        if f.i < 44: [f.px(27 + 6 * math.cos(q * .8 + f.i * .2), 7 + 7 * math.sin(q * .8 + f.i * .2), 'y') for q in range(8)]
        else: f.px(29, 13 + (f.i - 44) % 8, 'i')
