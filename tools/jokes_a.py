"""Jokes 1-50. Every function draws one frame; f.i is the frame index."""
import math, random
from engine import gif, ROCK, HEART, SPARK, scenery, rgb, textw
import numpy as np

# ---- being an AI -----------------------------------------------------------
@gif(56)
def captcha(f):
    "I'M NOT A ROBOT. Well."
    f.rover(-6, 0, f.st(0, 'open', 14, 'wide', 24, 'flat', 40, 'dead', 50, 'open'), arm=f.st(0, 'rest', 10, (28, 13), 13, 'rest', 26, (28, 13), 30, 'rest'))
    f.box(18, 0, 14, 21, 's', 'w'); f.text(20, 2, 'BOT', 'k'); f.text(22, 8, '?', 'k')
    f.box(21, 14, 5, 5, 'a', 'w')
    if f.on(12, 28): f.sweat(-3)
    if f.on(29, 52): f.line(21, 16, 23, 18, 'g'); f.line(23, 18, 27, 13, 'g')
    if f.on(38, 52):
        f.rect(18, 0, 14, 21, 'r'); f.line(21, 6, 28, 14, 'w'); f.line(28, 6, 21, 14, 'w')

@gif(66)
def berry(f):
    "How many Rs in strawberry?"
    f.rover(-6, 0, f.st(0, 'open', 12, 'flat', 30, 'happy', 38, 'wide', 48, 'sad', 58, 'open'), arm=f.st(0, 'rest', 28, 'up', 40, 'rest'), ly=0)
    f.spr(22, 17, ['..GgG..', '.rrrrr.', 'rrerrer', 'rrrrrrr', 'rerrerr', '.rrrrr.', '..rer..', '...r...'])
    if f.on(4, 28):
        f.say(15, 0, 'R=?'[:1 + (f.i - 4) // 2], tail=19)
        for j in range(f.i // 5 % 4): f.px(24 + 2 * j, 14, 'w')
    if f.on(28, 40): f.say(17, 0, 'R=2', tail=19)
    if f.on(40, 60): f.say(17, 0, 'R=3', 'w', 'r', 28)

@gif(60)
def sudo(f):
    "Make me a sandwich."
    if f.i < 30 or f.i >= 54: f.rover(-6, 0, f.st(0, 'open', 14, 'flat', 22, 'wide'))
    if f.i < 34: f.drone(22, 11 + f.i // 6 % 2)
    else: f.drone(22, f.k(34, 11, 40, 15, 50, 15, 54, 11), 0)
    if f.on(2, 12): f.say(9, 0, 'FOOD?', tail=26)
    if f.on(13, 18): f.say(18, 0, 'NO', tail=20)
    if f.on(20, 30): f.say(12, 0, 'SUDO', 'g', 'k', 26)
    if f.on(30, 54):
        f.spr(4, 17, ['..qqqqqqqqqq..', '.qeeeeeeeeeeq.', 'qqqqqqqqqqqqqq', 'gGggGgggGggGgg', 'oookkoooookkoo', 'oookkoooookkoo', 'yyyyyyyyyyyyyy', '.rrrrrrrrrrrr.', 'qqqqqqqqqqqqqq', '.qqqqqqqqqqqq.'])
        f.rect(5, 28, 13, 1, 'k', .4)
    if f.on(28, 34): f.disc(11, 19, 9 - (f.i - 28), 'w', .9)

@gif(70)
def paperclip(f):
    "One paperclip. Then two. Then the universe."
    f.rover(-6, 0, f.st(0, 'open', 10, 'happy', 26, 'star', 62, 'open'), arm=f.st(0, 'rest', 6, 'out', 10, 'up', 16, 'out', 62, 'rest'))
    clip = ['sss.', 's.sm', 's.sm', 's.sm', '..sm']
    n = 0 if f.i < 8 else int(1.13 ** (f.i - 8)) if f.i < 60 else 0
    rnd = random.Random(4)
    for j in range(min(n, 230)):
        x = rnd.gauss(26, 2 + j / 14); y = 24 - j / 9 + rnd.uniform(-1, 2)
        f.spr(int(x) - 1, int(y), clip, {'s': 'mswc'[j % 3], 'm': 's'})
    if f.on(60, 66): f.rect(0, 0, 32, 32, 'w', 1 - (f.i - 60) / 6)
    if f.on(1, 8): f.say(10, 0, 'MAKE', tail=20)

@gif(64)
def think(f):
    "2+2? Give me a minute."
    heat = f.kf(0, 0, 18, 0, 46, 1, 48, 0, 63, 0)
    f.rover(-6 + (f.i % 2 if f.on(34, 46) else 0), 0, f.st(0, 'open', 12, 'flat', 34, 'dizzy', 47, 'happy', 60, 'open'), arm=f.st(0, 'rest', 12, (27, 17), 47, 'up', 60, 'rest'),
            body=tuple(rgb('o') * (1 - heat) + rgb('ff3018') * heat) if heat else 'o')
    if f.on(2, 12): f.say(13, 0, '2+2', tail=27)
    if f.on(12, 46):
        for j, (x, y, r) in enumerate(((20, 9, 1), (23, 6, 1), (27, 4, 3))): f.disc(x, y, r, 'w')
        for j in range(3): f.px(25 + 2 * j, 4 - (f.i // 2 % 3 == j), 'k')
        if f.i > 24:
            for j in range(3): f.disc(5 + 3 * j, 9 - (f.i + j * 3) % 9, 1, 's', .7)
    if f.on(47, 60): f.say(22, 0, '4', tail=23)

@gif(58)
def right(f):
    "You're absolutely right!"
    bow = f.on(34, 40) or f.on(43, 49)
    f.rover(-6, 0, f.st(0, 'open', 12, 'wide', 20, 'flat', 28, 'happy', 54, 'open'), ly=1 if bow else 0, arm=f.st(0, 'rest', 28, 'up', 52, 'rest'))
    f.drone(22, 12 + f.i // 5 % 2)
    if f.on(2, 18): f.say(9, 0, '2+2=5', tail=26)
    if f.on(18, 28): f.say(17, 0, '...', tail=19)
    if f.on(28, 52): f.say(8, 0, 'RIGHT!', 'w', 'g', 18)

@gif(60, night=True)
def temp(f):
    "Somebody turned the temperature up."
    t = f.kf(0, 0, 14, 0, 40, 1, 50, 1, 54, 0, 59, 0)
    rnd = random.Random(f.i)
    col = 'o' if t < .15 else tuple(rgb('oyigcv'[f.i // 2 % 6]) * t + rgb('o') * (1 - t))
    f.rover(-6 + rnd.randint(-1, 1) * (t > .6), -rnd.randint(0, 3) * (t > .4), f.st(0, 'open', 14, 'wide', 26, 'dizzy', 54, 'open'), arm='up' if t > .3 and f.i % 4 < 2 else 'rest', body=col, w=f.i if t else 0)
    f.rect(26, 3, 3, 20, 'w'); f.disc(27, 25, 3, 'w'); f.disc(27, 25, 2, 'r'); h = 1 + 18 * t; f.rect(27, 23 - h, 1, h + 1, 'r')
    if t > .8:
        for j in range(4): f.px(rnd.randrange(22), rnd.randrange(12), rnd.choice('rygciv'))

@gif(66)
def context(f):
    "So nice to meet you. Again."
    full = f.k(0, 0, 6, 0, 40, 20, 41, 0, 65, 0)
    f.rover(-6, 0, f.st(0, 'happy', 18, 'open', 30, 'flat', 40, 'wide', 46, 'happy'), arm=f.st(0, 'up', 10, 'rest', 46, 'up'))
    f.drone(22, 11 + f.i // 6 % 2)
    f.box(1, 29, 30, 3, 's', 'k'); f.rect(2, 30, full * 28 // 20, 1, 'r' if full > 15 else 'g')
    if f.on(0, 10) or f.i >= 48: f.say(17, 0, 'HI!', tail=19)
    if f.on(12, 38):
        for j in range(3): f.rect(18, 2 + 2 * j, (f.i * (j + 2)) % 11 + 1, 1, 'w')
    if f.on(40, 46): f.say(16, 0, '???', tail=19)

@gif(64)
def rubberduck(f):
    "Explaining it to the duck fixes it."
    talk = f.on(4, 34)
    f.rover(-6, 0, f.st(0, 'sad', 4, 'open', 36, 'wide', 42, 'happy', 60, 'sad'), arm=f.st(0, 'rest', 4, 'out', 10, 'up', 16, 'out', 22, 'up', 28, 'out', 34, 'rest', 42, 'up', 60, 'rest'))
    if talk:
        rnd = random.Random(f.i // 3)
        f.box(18, 0, 14, 11, 'w', 'k')
        for j in range(4): f.rect(20 + j % 2 * 2, 2 + 2 * j, rnd.randint(3, 8), 1, 'gcyi'[(j + f.i // 3) % 4])
    f.spr(23, 20, ['..yyy..', '..ykyff', '..yyy..', 'y.yyyy.', 'yyyyyyy', '.yyyyy.', '..f.f..'])
    if f.on(36, 58):
        f.disc(26, 12, 3, 'y' if f.i > 38 else 'a'); f.rect(25, 15, 3, 2, 's')
        for a in range(6): f.px(26 + 6 * math.cos(a), 12 + 6 * math.sin(a), 'y')

@gif(60)
def nesting(f):
    "Rovers all the way down."
    o = f.k(0, 0, 8, 0, 14, 9, 42, 9, 50, 0, 59, 0)
    f.rover(-6, 0, f.st(0, 'open', 8, 'wide', 50, 'open'), clip=lambda x, y: y >= 17)
    f.rover(-6, -o, f.st(0, 'open', 8, 'wide', 50, 'open'), clip=lambda x, y: y + o < 17, shadow=0)
    if o > 6:
        p = f.k(14, 0, 18, 3, 36, 3, 40, 0)
        f.mini(3, 17 - p - 3)
    x = f.k(18, 8, 24, 22, 36, 22, 40, 8)
    if f.on(18, 40):
        f.mini(x, 22 - 6 * math.sin(math.pi * min(1, (f.i - 18) / 6)) if f.i < 24 else 22)
    if f.on(26, 38): f.spr(28, 25, ['.m.', 'oko', 't.t']); f.px(30, 20 - f.i % 3, 'y')
    if f.on(30, 38): f.px(19, 27, 'o'); f.px(19, 26, 'm')

# ---- computers -------------------------------------------------------------
@gif(60)
def loading(f):
    "99%... 1%."
    p = f.k(0, 1, 24, 99, 44, 99, 45, 1, 59, 1)
    f.rover(0, 0, f.st(0, 'open', 18, 'happy', 30, 'flat', 38, 'wide', 45, 'dead', 54, 'open'), arm='up' if f.on(18, 28) else 'rest')
    f.rect(0, 0, 32, 9, 'k'); f.box(1, 1, 16, 7, 'w'); f.rect(3, 3, p * 12 // 99, 3, 'g' if p < 99 else 'y')
    f.text(19, 2, f'{p}%', 'w')

@gif(64)
def bsod(f):
    ":( Your rover ran into a problem."
    f.rover(0, 0, f.st(0, 'open', 10, 'wide', 56, 'open'), arm='up' if f.on(56, 62) else 'rest', w=f.i if f.i < 10 else 0)
    if f.on(8, 14):
        for y in range(0, 32, 3): f.a[y:y + 2] = np.roll(f.a[y:y + 2], random.Random(f.i * 40 + y).randint(-9, 9), 1)
    if f.on(14, 42):
        f.rect(0, 0, 32, 32, '1450c8'); f.text(3, 3, ':', 'w'); f.text(5, 3, '(', 'w')
        f.rect(3, 12, 24, 1, 'w'); f.rect(3, 14, 18, 1, 'w'); f.text(3, 18, f'{min(100, (f.i - 14) * 5)}%', 'w')
        f.mini(24, 24, True)
    if f.on(42, 48): f.rect(0, 0, 32, 32, 'k')
    if f.on(48, 56):
        f.rect(0, 0, 32, 32, 'k'); f.text(2, 3, '>OK' if f.i > 51 else '>', 'g')
        if f.i % 4 < 2: f.rect(17 if f.i > 51 else 7, 7, 3, 1, 'g')

@gif(60)
def notfound(f):
    "404: ground not found."
    if f.i >= 14:
        g = f.st(14, 1, 50, 0)
        if g: f.rect(0, 20, 32, 12, 'w'); [f.rect(x, y, 4, 4, 'cdcddc') for x in range(0, 32, 8) for y in range(20, 32, 8)]; [f.rect(x + 4, y + 4, 4, 4, 'cdcddc') for x in range(0, 32, 8) for y in range(20, 32, 8)]
    y = f.k(0, 0, 30, 0, 38, 34, 50, -34, 56, 0)
    f.rover(0, y, f.st(0, 'open', 16, 'open', 22, 'wide', 56, 'open'), ly=1 if f.on(17, 22) else 0, arm='up' if f.on(24, 50) else 'rest', shadow=f.i < 14 or f.i > 50)
    if f.on(16, 50): f.text(1, 1, '404', 'r', 'k')

@gif(60, night=True)
def teleport(f):
    "Beam me up. All of me."
    beam = f.on(8, 18) or f.on(26, 34)
    if f.i < 14: f.rover(-7, 0, f.st(0, 'open', 8, 'happy'))
    else:
        f.rover(-7, 0, wheels=1, hull=0, cam=0, dish=0, w=f.i if f.i >= 42 else 0) if f.i < 44 else None
        y = f.k(30, -3, 34, -3, 37, 7)
        if f.on(30, 44): f.rover(7, y, f.st(30, 'happy', 35, 'wide', 38, 'sad'), wheels=0, shadow=0)
    if f.i >= 44:
        d = f.k(44, 7, 50, -7); f.rover(d, f.k(44, 7, 48, 0), f.st(44, 'flat', 54, 'open'), w=f.i)
    if beam:
        x = 9 if f.i < 20 else 23; k = f.i % 3
        for j in range(26): f.px(x - 8 + (j * 7 + f.i * 3) % 17, 27 - (j * 5 + f.i * 2) % 26, 'cwl'[(j + k) % 3])
        f.rect(x - 8, 0, 17, 28, 'c', .25)
    f.rect(1, 28, 16, 1, 'c' if beam and f.i < 20 else 's')

@gif(62)
def clone(f):
    "Copy, paste, regret."
    f.rover(-9, 0, f.st(0, 'open', 24, 'wide', 32, 'angry', 56, 'open'), lx=1 if f.on(24, 56) else 0, arm=f.st(0, 'rest', 36, 'out', 38, 'rest', 40, 'out', 42, 'rest'))
    if f.on(2, 8): f.text(16, 2, 'COPY', 'w', 'k')
    if f.on(6, 10): f.box(0, 3, 19, 26, 'c')
    if f.on(12, 18): f.text(12, 2, 'PASTE', 'w', 'k')
    if f.on(18, 54):
        al = .4 if f.i in (18, 20, 52, 53) else 1
        f.rover(10, 0, f.st(18, 'open', 24, 'wide', 32, 'angry'), hflip=True, al=al, lx=1 if f.i > 23 else 0)
    if f.on(32, 48): f.text(10, 0, 'FAKE!' if f.i // 4 % 2 else 'FAKE', 'r', 'w')

@gif(64, night=True)
def tetris(f):
    "Line clear."
    f.rect(0, 0, 32, 32, '0a0a16')
    for x in (3, 28): f.rect(x, 0, 1, 32, 's')
    B = lambda x, y, c: (f.rect(4 + 4 * x, y, 4, 4, c), f.rect(4 + 4 * x, y, 4, 1, 'w', .45), f.rect(4 + 4 * x + 3, y, 1, 4, 'k', .4))
    clear = f.on(30, 38)
    if f.i < 38:
        for x, c in ((0, 'r'), (1, 'r'), (4, 'g'), (5, 'g')): B(x, 28, 'w' if clear and f.i % 2 else c)
        for x, c in ((0, 'y'), (5, 'v')): B(x, 24, 'w' if clear and f.i % 2 else c)
    y = f.k(0, -10, 24, 22, 60, 22);
    if True:
        yy = min(22, -10 + f.i // 2 * 3)
        def crab(y, e):
            f.rect(8 + 1, y - 1, 1, 1, 'm'); f.rect(16, y - 2, 2, 2, 'm'); f.px(17, y - 1, 'c')
            f.rect(8, y, 16, 6, 'o'); f.rect(8, y, 16, 1, 'h')
            f.rect(12, y + 2, 2, 3 if e else 2, 'k'); f.rect(18, y + 2, 2, 3 if e else 2, 'k')
            f.rect(8, y + 6, 16, 1, 'u')
            for q in (10, 15, 20): f.rect(q, y + 7, 3, 3, 't')
        if f.i < 30: crab(yy, f.i > 18)
        elif clear and f.i % 2: f.rect(8, 22, 16, 10, 'w')
    if f.i >= 38:
        f.text(6, 10, '+100', 'y');
        if f.i > 44: f.text(9, 18, 'OOPS', 'o')

@gif(68)
def snake(f):
    "Eat. Grow. Panic."
    f.rect(0, 0, 32, 32, '14301c')
    for x in range(0, 32, 4):
        for y in range(0, 32, 4):
            if (x + y) // 4 % 2: f.rect(x, y, 4, 4, '183a22')
    path = [(x, 4) for x in range(0, 7)] + [(6, y) for y in range(3, 0, -1)] + [(x, 1) for x in range(5, 0, -1)] + [(1, y) for y in range(2, 7)] + [(x, 6) for x in range(2, 7)] + [(6, 5), (6, 4), (5, 4), (4, 4), (3, 4)] + [(3, 5)] + [(3, 6)]
    t = min(f.i // 2, 26); ln = 2 + (t > 5) + 2 * (t > 9) + 3 * (t > 13) + 4 * (t > 17) + 4 * (t > 21)
    seg = [path[max(0, t - j)] for j in range(min(ln, t + 1))]
    dead = f.i >= 54
    for at, (ax, ay) in ((5, (5, 4)), (9, (6, 1)), (13, (2, 1)), (17, (1, 4)), (21, (4, 6))):
        if at - 5 < t <= at: f.disc(ax * 4 + 2, ay * 4 + 2, 1.4, 'r'); f.px(ax * 4 + 2, ay * 4, 'g')
    if not (dead and f.i % 4 < 2):
        for j, (x, y) in enumerate(seg[::-1]):
            f.rect(x * 4, y * 4, 4, 4, 'o' if (len(seg) - j) % 2 else 'h')
        x, y = seg[0]; f.rect(x * 4, y * 4, 4, 4, 'o'); f.px(x * 4 + 1, y * 4 - 1, 'm')
        for q in (0, 2): f.px(x * 4 + q + (q > 0), y * 4 + 1, 'k')
        if dead: f.px(x * 4 + 1, y * 4 + 2, 'k'); f.px(x * 4 + 2, y * 4 + 2, 'k')
    if f.i >= 58: f.text(6, 13, 'OUCH!', 'w', 'r')

@gif(56)
def block(f):
    "Bonk the ? block for a coin. Or not."
    j = f.k(0, 0, 8, 0, 11, -3, 14, 0, 26, 0, 29, -3, 32, 0, 55, 0)
    used = f.on(29, 52)
    f.rover(-6, j, f.st(0, 'open', 11, 'happy', 24, 'star', 32, 'wide', 38, 'dead', 52, 'open'), arm='up' if f.on(7, 15) or f.on(25, 33) else 'rest')
    b = 2 if f.i in (11, 12, 29, 30) else 3
    f.box(18, b, 7, 7, 'Y', 'a' if used else 'y')
    if not used: f.text(20, b + 1, '?', 'k')
    if f.on(12, 24): y = f.k(12, 1, 16, -2, 23, 12); f.disc(f.k(12, 22, 16, 28, 23, 29), y + 1, 2, 'y')
    if f.on(18, 26): f.text(25, 14, '+1', 'y')
    if f.on(30, 52):
        x = f.k(30, 18, 37, 4, 45, 4, 52, -8); y = f.kf(30, 0, 33, -5, 37, 4, 41, 0, 45, 6, 52, 23)
        f.spr(x, y, ROCK)
        if f.on(37, 44): f.spr(1, 4, SPARK); f.spr(12, 4, SPARK)

@gif(72, ms=80)
def flappy(f):
    "Tap to not die."
    f.a = scenery(False, scroll=f.i * 2, mountains=False)
    f.rect(0, 0, 32, 28, '4ec0ca'); f.rect(0, 28, 32, 4, 'ded895'); f.rect(0, 28, 32, 1, '74bf2e')
    for j, gap in enumerate((9, 14, 6)):
        x = 36 + j * 26 - f.i * 1.35
        for y, h in ((0, gap), (gap + 13, 28 - gap - 13)): f.rect(x, y, 6, h, '74bf2e'); f.rect(x + 1, y, 1, h, '9ee05a')
        f.rect(x - 1, gap - 2, 8, 2, '558022'); f.rect(x - 1, gap + 13, 8, 2, '558022')
    hit = f.i >= 56
    y = f.kf(0, 14, 6, 11, 12, 15, 18, 11, 24, 13, 28, 13, 34, 15, 40, 18, 46, 16, 52, 14, 56, 14, 62, 22, 71, 22)
    if not hit: y += (0, -1, -1, 0, 1, 1)[f.i % 6]
    f.spr(6, y, ['.m..mm.', 'ooooooo', 'ooookok', 'ooooooo', '.t.t.t.'] if not hit else ['.t.t.t.', 'ooooooo', 'ooookok', 'ooooooo', '.m..mm.'])
    if not hit: f.rect(4, y + (1 if f.i % 6 < 3 else 3), 3, 1, 'w')
    f.text(14, 1, '0' if f.i < 28 else '1' if f.i < 50 else '2', 'w') if not hit else f.text(9, 10, 'BONK', 'w', 'r')

@gif(64, ms=70)
def breakout(f):
    "Demolition by forehead."
    f.rect(0, 0, 32, 32, '0a0a1c')
    pts = [(16, 21), (4, 9), (0, 12), (10, 21), (20, 6), (31, 15), (25, 21), (12, 3), (5, 21), (16, 21)]
    seg = f.i / 64 * 9; q = int(seg); u = seg - q
    bx = pts[q][0] + (pts[q + 1][0] - pts[q][0]) * u; by = pts[q][1] + (pts[q + 1][1] - pts[q][1]) * u
    gone = {(0, 2), (1, 2)} if q >= 1 else set()
    if q >= 4: gone |= {(4, 2), (5, 2), (5, 1)}
    if q >= 7: gone |= {(2, 2), (3, 2), (2, 1), (3, 1), (3, 0)}
    if f.i < 62:
        for r, c in enumerate('ryg'):
            for x in range(8):
                if (x, r) not in gone: f.rect(x * 4, 1 + r * 3, 3, 2, c)
    px = int(np.interp(f.i / 64 * 9, [0, 3, 6, 8, 9], [16, 10, 24, 6, 16]))
    f.rect(px - 5, 22, 10, 4, 'o'); f.rect(px - 5, 22, 10, 1, 'h'); f.px(px - 2, 24, 'k'); f.px(px + 2, 24, 'k')
    for w in (-4, -1, 2): f.rect(px + w, 26, 2, 2, 't')
    f.rect(int(bx), int(by), 2, 2, 'w')
    for t0 in (1, 4, 7):
        if 0 <= seg - t0 < .4: f.spr(pts[t0][0] - 1, pts[t0][1] - 1, SPARK)

@gif(66, night=True)
def continue_(f):
    "CONTINUE? Checking for change."
    f.rect(0, 0, 32, 32, 'k')
    n = f.st(0, 9, 7, 8, 14, 7, 21, 3, 28, 2, 35, 1)
    if f.i < 46:
        f.text(1, 1, 'COIN?', 'y' if f.i % 8 < 5 else 'Y'); f.text(25, 1, str(n), 'r')
        f.rover(0, 2, f.st(0, 'dead', 18, 'shut', 24, 'open', 34, 'wide'), arm=f.st(0, 'rest', 24, 'down', 34, 'out'), shadow=0, lx=0)
        if f.on(24, 34): f.sweat(3, 2)
        if f.i >= 38: f.disc(f.k(38, 29, 44, 29), f.k(38, 15, 44, 6), 2, 'y')
    elif f.i < 54: f.rect(0, 0, 32, 32, 'w', (54 - f.i) / 8); f.text(4, 12, '1 CR', 'g')
    else: f.text(4, 8, 'OUT OF', 'r'); f.text(3, 16, 'ORDER', 'r')

@gif(58)
def cursor(f):
    "Dragged to the trash. Restored. Barely."
    bx = 23
    f.spr(bx, 21, ['.sssss.', 'sssssss', '.wawaw.', '.wawaw.', '.wawaw.', '.wwwww.'])
    x = f.k(0, -8, 12, -8, 24, 9, 30, 9, 44, 9, 52, -8); y = f.k(0, 0, 10, 0, 14, -8, 24, -8, 28, -4, 52, 0)
    if f.i < 28: f.rover(x, y, f.st(0, 'open', 10, 'wide'), arm='up' if f.i > 12 else 'rest', wheels=1)
    elif f.i < 44: f.spr(bx + 1, 18, ['.m..m', 'okoko', 'ooooo'][:3]); f.rect(bx, 21, 7, 1, 's')
    else: f.rover(f.k(44, 6, 54, -8), 0, f.st(44, 'dizzy', 54, 'open'), w=f.i)
    cx, cy = f.kf(0, 28, 8, 10, 12, 10, 24, 27, 30, 27, 36, 20, 42, 26, 46, 26, 52, 12, 57, 28), f.kf(0, 6, 8, 15, 12, 15, 14, 7, 24, 7, 30, 10, 42, 16, 52, 15, 57, 6)
    f.spr(cx, cy, ['w....', 'ww...', 'www..', 'wwww.', 'wwwww', 'ww...', 'w.w..'], {'w': 'w'}); f.px(cx + 1, cy + 2, 'a')
    if f.on(34, 42): f.text(2, 6, 'UNDO', 'k', 'w')

@gif(64)
def solitaire(f):
    "You win."
    path = []
    x, y, vx, vy = 0., 2., 1.15, 0.
    for t in range(56):
        path.append((x, y)); x += vx; vy += .55; y += vy
        if y > 23: y = 23; vy = -vy * .82
        if x > 32: x = -5; vx = .9 + (t % 3) * .3; y = 3; vy = 0
    f.rect(0, 0, 32, 32, '0a6e32')
    for j in range(4): f.box(2 + j * 7, 1, 6, 8, 'k', 'w'); f.spr(3 + j * 7, 3, HEART if j % 2 else ['.k.', 'kkk', '.k.'], {'r': 'r'})
    if f.i < 57:
        for q in path[:f.i]: f.mini(*map(int, q))
    if f.on(36, 57): f.text(4, 14, 'YOU WIN', 'y', 'k')

@gif(60)
def pixel(f):
    "There's a dead pixel on your matrix."
    pos = f.st(0, (25, 12), 22, (4, 9), 38, (28, 25))
    f.rover(-6 if f.i < 24 or f.i >= 54 else 2 if f.i < 40 else -6, 0, f.st(0, 'open', 6, 'flat', 20, 'happy', 24, 'wide', 30, 'flat', 42, 'angry', 54, 'open'),
            arm=f.st(0, 'rest', 8, 'out', 11, 'up', 14, 'out', 17, 'up', 20, 'rest', 44, 'down'), hflip=f.on(24, 40))
    if f.on(8, 20): f.rect(23 + f.i % 3, 11 + f.i % 2, 3, 3, 'c', .8)
    if not f.on(17, 22): f.rect(*pos, 1, 1, '00ff28')
    if f.on(48, 54): f.rect(0, 0, 32, 32, 'k', .85); f.px(28, 25, '00ff28')

@gif(60)
def cookies(f):
    "ACCEPT ALL. All of them."
    n = f.k(0, 0, 20, 0, 48, 60, 50, 60, 56, 0)
    f.rover(-6, 0, f.st(0, 'open', 16, 'happy', 26, 'wide', 38, 'dizzy', 56, 'open'), arm=f.st(0, 'rest', 12, 'out', 16, 'rest'))
    if f.i < 20:
        f.box(14, 0, 18, 11, 's', 'w'); f.text(16, 3, 'YES!' if f.i > 12 else 'OK?', 'g' if f.i > 12 else 'k')
    rnd = random.Random(5)
    for j in range(n):
        x = rnd.randrange(-1, 30); rest = 28 - (j // 9) * 3 + rnd.randint(-1, 1)
        y = min(rest, (f.i - 20 - j * .42) * 3) if f.i < 50 else rest + (f.i - 50) * 5
        f.spr(x, y, ['.qq.', 'qNqq', 'qqNq', '.Nq.'])

@gif(64)
def cloud(f):
    "Cloud storage."
    f.rover(-6, 0, f.st(0, 'open', 14, 'happy', 32, 'wide', 40, 'dead', 58, 'open'), arm=f.st(0, 'rest', 6, 'up', 16, 'rest'))
    g = 0 if f.i < 16 else 1 if f.i < 32 else 0
    col = 'w' if f.i < 26 else 's' if f.i < 32 else 'a'
    if f.i >= 54: col = 'w'
    cx = f.k(0, 24, 26, 24, 34, 13, 50, 13, 60, 24)
    if f.on(6, 16): f.box(18 + f.k(6, 0, 15, 4), f.k(6, 9, 15, 3), 5, 5, 'Y', 'y')
    if f.on(33, 54):
        rnd = random.Random(2)
        for j in range(9): f.box(rnd.randrange(2, 20), (f.i * 2 + j * 7) % 28 + 4, 4, 5, 's', 'w' if j % 2 else 'y')
    for dx, dy, r in ((-5, 1, 2), (0, 0, 3 + g), (5, 1, 2), (0, 2, 2), (-3, 2, 2), (3, 2, 2)): f.disc(cx + dx, 3 + dy, r, col)

@gif(60)
def python(f):
    "import python"
    f.rover(-3, 0, f.st(0, 'happy', 12, 'wide', 26, 'wide', 34, 'dead', 50, 'open'), arm=f.st(0, 'up', 10, 'rest'), ly=1 if f.on(12, 24) else 0)
    if f.i < 12: f.text(2, 0, 'IMPORT', 'y', '1c2f86')
    L = f.k(8, 0, 30, 64, 44, 64, 54, 0)
    for t in range(L):
        if t < 14: x, y = 32 - t, 26 + math.sin(t * .7 + f.i * .5)
        else:
            q = (t - 14) / 50; turn = q * 3 * 2 * math.pi; x = 13 + 11 * math.cos(turn); y = 25 - q * 11
            if math.sin(turn) > 0 and t < L - 1: continue
        f.rect(x, y, 2, 2, 'y' if t // 3 % 2 else '3c78b4')
    if f.on(30, 48): f.rect(20, 11, 5, 4, '3c78b4'); f.px(23, 12, 'w'); f.px(25, 13, 'r') if f.i % 6 < 3 else None; f.spr(25, 6 - (f.i - 30) // 6, HEART)

@gif(60)
def password(f):
    "Password strength: weak."
    lift = f.on(14, 30)
    f.rover(-6, 0, f.st(0, 'open', 8, 'angry', 34, 'sad', 54, 'open'), arm='up' if lift and f.i % 6 < 3 else 'out' if lift else 'rest')
    f.box(14, 0, 18, 7, 's', 'w'); [f.px(17 + 3 * j, 3, 'k') for j in range(min(5, f.i // 2))]
    if lift: y = 10 if f.i % 6 < 3 else 14; f.rect(19, y, 8, 1, 'm'); f.rect(18, y - 2, 2, 5, 'a'); f.rect(26, y - 2, 2, 5, 'a')
    if f.i >= 32 and f.i < 56: f.text(14, 9, 'WEAK', 'w', 'r')
    elif lift: f.rect(16, 8, (f.i - 14) // 2, 2, 'g')

@gif(64)
def printer(f):
    "PC LOAD LETTER."
    kick = f.on(28, 31) or f.on(34, 37)
    f.rover(-7 + (2 if kick else 0), 0, f.st(0, 'open', 14, 'flat', 26, 'angry', 40, 'wide', 60, 'open'), arm='out' if kick or f.on(4, 8) else 'rest')
    s = f.i % 2 if f.on(8, 40) else 0
    f.rect(20 + s, 18, 12, 8, 's'); f.rect(20 + s, 18, 12, 1, 'w'); f.rect(22 + s, 21, 8, 1, 'k'); f.px(30, 24, 'g' if f.i < 14 or f.i > 58 else 'r')
    f.rect(22, 14, 8, 4, 'w')
    if f.on(14, 40): f.text(16, 1, 'JAM!', 'w', 'r')
    if f.on(40, 60):
        L = (f.i - 40) * 3
        for t in range(L):
            x = 25 - t if t < 30 else -5 + (t - 30); y = 22 + 3 * math.sin(t * .35) if t < 30 else 12 + 4 * math.sin(t * .3)
            f.rect(x, y, 2, 4, 'w' if t % 4 else 's')

@gif(60)
def monday(f):
    "Not again."
    d = f.i // 10; days = ['SUN', 'MON', 'MON', 'MON', 'MON', 'SUN']
    t = days[d]; mon = t == 'MON'
    f.rover(-6, 1 if mon else 0, 'happy' if not mon else f.st(10, 'wide', 16, 'sad', 24, 'flat', 40, 'dead'), arm='up' if not mon else 'rest', ly=1 if mon else 0)
    f.box(16, 1, 16, 14, 's', 'w'); f.rect(16, 1, 16, 3, 'r'); f.text(17 if mon else 18, 7, t, 'k')
    q = f.i % 10
    if q > 6: f.rect(17, 5 + (q - 7) * 3, 14, 9 - (q - 7) * 2, 'e'); f.rect(17, 14 + q - 7, 14, 1, 's')

@gif(62)
def inbox(f):
    "Inbox zero was one second ago."
    n = 0 if f.i < 14 else min(999, int(1.22 ** (f.i - 13))) if f.i < 54 else 0
    f.rover(-6, 0, f.st(0, 'happy', 16, 'wide', 30, 'dizzy', 54, 'happy'), arm=f.st(0, 'up', 16, 'rest', 54, 'up'))
    rnd = random.Random(7)
    for j in range(min(70, n)):
        x = rnd.randrange(-2, 28); y = 27 - (j // 7) * 3
        f.box(x, y, 6, 4, 's', 'w'); f.px(x + 2, y + 1, 's'); f.px(x + 3, y + 1, 's')
    f.rect(17, 0, 15, 8, 'r' if n else 'g'); t = str(n); f.text(25 - textw(t) // 2, 2, t, 'w')
    if f.on(50, 54): f.rect(0, 0, 32, 32, 'w', .8)

@gif(56)
def mute(f):
    "You're on mute."
    talk = f.i % 6 < 3 and f.i < 36
    f.rect(0, 0, 32, 32, '1c1c28'); f.rect(1, 1, 20, 25, '66223a')
    keep = f.a.copy()
    f.rover(-5, 2, f.st(0, 'happy', 14, 'star', 30, 'wide', 40, 'sad'), arm='up' if talk else 'out' if f.i < 36 else 'rest', shadow=0)
    f.a[:, 21:] = keep[:, 21:]; f.a[26:] = keep[26:]
    for j in range(3):
        f.rect(22, 1 + j * 9, 9, 7, 'nAp'[j]); f.rect(24, 4 + j * 9, 5, 3, 'o' if j == 0 else 'a' if j == 1 else 'b')
        f.px(25, 5 + j * 9, 'k'); f.px(27, 5 + j * 9, 'k')
        if f.on(24, 40): f.text(24, 2 + j * 9, '!' if (f.i // 3 + j) % 2 else '?', 'y')
    on = f.i >= 42
    f.disc(11, 28, 3, 'g' if on else 'r'); f.rect(11, 26, 1, 3, 'w'); f.px(11, 30, 'w')
    if not on: f.line(8, 31, 14, 25, 'w')
    if f.on(26, 40): f.text(2, 3, 'MUTE', 'w', 'r')

@gif(66)
def stonks(f):
    "Only up. Then not."
    pts = [(15, 18), (17, 14), (19, 16), (22, 10), (24, 12), (26, 5), (28, 7), (30, 1)]
    f.rect(0, 0, 32, 21, '10142a')
    for y in (5, 10, 15): f.rect(0, y, 32, 1, '222a4a')
    pr = f.kf(0, 0, 34, 7); k = int(pr)
    for a, b in zip(pts[:k], pts[1:]): f.line(*a, *b, 'g')
    if k < 7: u = pr - k; f.line(*pts[k], pts[k][0] + (pts[k + 1][0] - pts[k][0]) * u, pts[k][1] + (pts[k + 1][1] - pts[k][1]) * u, 'g')
    if f.i >= 36: f.line(30, 1, 28, min(31, 1 + (f.i - 36) * 4), 'r')
    if f.i >= 44: f.rect(26, 21, 5, 3, 'k'); f.dust(28, 21, f.i - 44)
    f.rover(-6, 0, f.st(0, 'open', 10, 'happy', 24, 'dollar', 38, 'wide', 46, 'dead', 62, 'open'), arm=f.st(0, 'rest', 12, 'up', 40, 'rest'))

@gif(60)
def conflict(f):
    "Merge conflict."
    s = f.k(0, 0, 10, 0, 22, 6, 34, 6, 38, 0, 59, 0)
    bad = 38 <= f.i < 56
    e = f.st(0, 'open', 8, 'wide', 38, 'dizzy', 56, 'open')
    j = f.i % 2 if f.on(10, 22) else 0
    f.rover(-s - j, 0, e, clip=lambda x, y: x < 16)
    f.rover(s + j, -3 if bad else 0, e, clip=lambda x, y: x >= 16, shadow=0)
    if s > 3: f.rect(16 - s, 13, 1, 7, 'w'); f.rect(16 + s, 13, 1, 7, 'w')
    if f.on(8, 36): f.text(0, 0, '<<<', 'r', 'k'); f.text(21, 0, '>>>', 'g', 'k')
    if f.on(40, 55): f.text(1, 0, 'MERGED', 'g', 'k')

@gif(48)
def fine(f):
    "This is fine."
    f.rect(0, 0, 32, 20, 'f', .25)
    f.fire(0, 32, 16, 27, 1)
    f.rover(-5, 0, f.st(0, 'happy', 30, 'open', 36, 'happy'), arm=f.st(0, 'out', 14, 'up', 20, 'out'))
    y = 13 if not f.on(14, 20) else 7
    f.rect(23, y - 1, 4, 4, 'w'); f.px(27, y, 'w'); f.px(27, y + 1, 'w'); f.px(24, y - 3 - f.i % 2, 's')
    f.fire(-1, 10, 7, 32, 2); f.fire(20, 13, 9, 32, 3); f.fire(9, 12, 5, 32, 4)
    if f.on(22, 42): f.say(14, 0, 'FINE', tail=17)

# ---- space and science -----------------------------------------------------
@gif(60)
def magnet(f):
    "Powerful science instrument. Too powerful."
    on = f.on(12, 40)
    y = f.k(0, -9, 8, 0, 44, 0, 52, -9)
    f.k(0, 0, 16, 0, 20, 6, 40, 6, 46, 0)
    f.rover(-6 , f.k(20, 0, 28, 0, 32, -4, 40, -4, 43, 0), f.st(0, 'open', 10, 'wide', 42, 'dead', 54, 'open'), mast=0, arm='rest', cam=not f.on(16, 46))
    if f.on(16, 46):
        x = f.k(16, 13, 20, 20, 40, 20, 45, 13); yy = f.k(16, 4, 20, 9, 40, 9, 45, 4); f.rect(x, yy, 4, 3, 'm'); f.px(x, yy + 1, 't'); f.px(x + 3, yy + 1, 'l')
        f.line(15, 12, x + 2, yy + 3, 's')
    f.rect(18, y, 9, 3, 'r'); f.rect(18, y, 3, 8, 'r'); f.rect(24, y, 3, 8, 'r'); f.rect(18, y + 6, 3, 2, 'w'); f.rect(24, y + 6, 3, 2, 'w')
    if on:
        for j in range(3): f.px(19 + j * 3, 9 + (f.i + j) % 3 * 2 + y, 'c')

@gif(64, night=True)
def meteor(f):
    "Got it! ...oh."
    f.rover(-6, 0, f.st(0, 'open', 6, 'wide', 24, 'happy', 38, 'wide'), arm=f.st(0, 'rest', 8, 'up', 36, 'rest', 44, 'up'), ly=-1 if f.on(6, 20) or f.i > 38 else 0) if f.i < 54 else None
    f.disc(21, 9, 2, 'n') if f.on(8, 36) else None
    if f.on(10, 20):
        t = (f.i - 10) / 10; x, y = 32 - 11 * t, -4 + 13 * t; f.disc(x, y, 1, 'a'); [f.px(x + j, y - j, 'yfr'[j % 3]) for j in range(1, 5)]
    if f.on(20, 36): f.disc(21, 8, 1, 'a'); f.spr(24, 4, SPARK) if f.i % 4 < 2 and f.i < 30 else None
    if f.on(38, 54):
        t = (f.i - 38) / 16; f.disc(26 - 10 * t, -16 + 26 * t, 13, 'f'); f.disc(27 - 10 * t, -17 + 26 * t, 12, 'a'); f.disc(24 - 10 * t, -14 + 26 * t, 3, 'A'); f.disc(31 - 10 * t, -11 + 26 * t, 2, 'A')
    if f.on(54, 58): f.rect(0, 0, 32, 32, 'w')
    if f.i >= 58: f.rect(0, 0, 32, 32, 'k'); f.text(8, 13, 'OOPS', 'o')

@gif(60, night=True)
def blackhole(f):
    "Lab-grown black hole. It was hungry."
    x, y = 25, 14; r = f.kf(0, 0, 6, 1, 16, 1, 36, 5, 46, 5, 50, 1, 54, 0)
    pull = f.kf(0, 0, 16, 0, 38, 1, 48, 1, 49, 0)
    gone = f.on(38, 48)
    if pull and not gone:
        src = f.a.copy(); yy, xx = np.mgrid[:32, :32]; d = np.hypot(xx - x, yy - y) + .1
        q = 1 + pull * 8 / d; sy = np.clip(y + (yy - y) * q, 0, 31).astype(int); sx = np.clip(x + (xx - x) * q, 0, 31).astype(int); f.a = src[sy, sx]
    if gone: f.rect(0, 0, 32, 32, 'k')
    else: f.rover(-6 + int(pull * 10), -int(pull * 4), f.st(0, 'happy', 14, 'wide', 49, 'dizzy', 57, 'happy'), arm=f.st(0, 'out', 14, 'rest'))
    if r > .4:
        a = f.i * .6
        f.disc(x, y, r + 1.5, 'f'); f.disc(x, y, r + .7, 'y'); f.disc(x, y, r, 'k')
        for j in range(6): f.px(x + (r + 3) * math.cos(a + j), y + (r + 3) * .5 * math.sin(a + j), 'e')
    if f.on(42, 48): f.text(2, 12, 'BURP', 'g')

@gif(56)
def telescope(f):
    "It looked back."
    f.rover(-9, 0, f.st(0, 'open', 8, 'flat', 28, 'wide', 50, 'open'), arm='out' if f.on(4, 46) else 'rest', lx=1)
    s = f.i % 2 if f.on(28, 40) else 0
    f.line(20, 18, 17, 27, 'n'); f.line(20, 18, 23, 27, 'n')
    for j in range(8): f.rect(16 + j + s, 17 - j // 2, 2, 2 + j // 4, 's' if j % 3 else 'm')
    if f.on(14, 48):
        o = f.st(14, 1, 17, 3, 20, 5, 24, 5, 25, 1, 27, 5, 44, 3, 46, 1);
        yy, xx = np.mgrid[:32, :32]; m = ((xx - 23) / 8.5) ** 2 + ((yy - 6) / (o + .4)) ** 2 < 1
        f.a[m] = rgb('w')
        if o > 2: lx = f.st(14, 3, 30, -3, 40, 0); f.disc(23 + lx, 6, min(3, o - 1), 'g'); f.disc(23 + lx, 6, 1, 'k')

@gif(60)
def volcano(f):
    "Pressure, corked."
    f.spr(20, 17, ['....NN....', '...nnnn...', '...nnNn...', '..nnnnNn..', '..nNnnnnn.', '.nnnnNnnnn', '.nnNnnnnNn', 'nnnnnnNnnn', 'nnnnnnnnnn', 'NNNNNNNNNN'], {'n': '4a2438', 'N': '2e1626'})
    plug = f.on(14, 34)
    j = f.i % 2 if f.on(22, 34) else 0
    f.rover(-7, 0, f.st(0, 'open', 4, 'wide', 16, 'happy', 24, 'open', 30, 'wide', 36, 'dead', 54, 'open'), arm=f.st(0, 'rest', 8, (27, 13), 14, 'rest'))
    if f.on(8, 14): f.rect(20, 11, 3, 3, 'q')
    if plug: f.rect(24 + j, 14, 3, 4, 'q'); f.rect(24 + j, 14, 3, 1, 'e')
    if f.i < 14 or f.i > 54:
        for q in range(3): f.disc(25 + q % 2, 14 - (f.i + q * 4) % 12, 1, 's', .6)
    if f.on(34, 54):
        rnd = random.Random(1)
        f.fire(23, 5, max(1, 17 - (f.i - 34) // 2), 18)
        for q in range(12): t = (f.i - 34 + q) % 12; v = rnd.uniform(-1.6, 1.6); f.px(25 + v * t, 14 - 3 * t + .27 * t * t, 'rfy'[q % 3])
        if f.i < 40: f.rect(24, 14 - (f.i - 34) * 4, 3, 3, 'q')

@gif(58)
def xray(f):
    "So THAT's what powers it."
    x = f.k(0, -14, 10, -14, 22, 6, 44, 6, 54, 32)
    f.rover(0, 0, f.st(0, 'open', 28, 'wide', 44, 'sad', 52, 'open'), w=f.i)
    if x > -14:
        x0, x1 = x + 1, x + 15
        for X in range(max(0, x0), min(32, x1)):
            f.a[8:29, X] = f.a[8:29, X] * .12 + rgb('0c3c50') * .88
        g = lambda X: x0 <= X < x1
        for X in range(9, 25):
            if g(X):
                f.px(X, 13, 'c'); f.px(X, 20, 'c')
        for a in range(40):
            X, Y = 16 + 6 * math.cos(a), 20 + 6 * math.sin(a) * .95 - 1
            if g(X): f.px(X, Y, 'c')
        for q in range(4):
            a = f.i * .5 + q * 1.57
            for r in (4, 5):
                X, Y = 16 + r * math.cos(a), 19 + r * math.sin(a)
                if g(X): f.px(X, Y, '2a96aa')
        if g(13) and g(19): f.spr(13, 18, ['....ww.', '.wwwwkw', 'wwwwwww', 'wwwwww.', ['.w..w..', '..ww...'][f.i % 2]], {'w': 'e'})
        f.box(x, 7, 16, 23, 's')

@gif(64, night=True)
def lamp(f):
    "Who left the moon on?"
    pull = f.on(12, 16) or f.on(36, 40)
    off = f.on(14, 38)
    f.rover(-7, 0, f.st(0, 'open', 4, 'flat', 18, 'shut', 34, 'open', 40, 'flat', 46, 'open'), arm=f.st(0, 'rest', 6, (30, 9), 17, 'rest', 34, (30, 9), 41, 'rest'))
    f.disc(26, 4, 3, 'e'); f.px(25, 3, 'q'); f.px(27, 5, 'q')
    y = 11 if pull else 9
    f.rect(23, 7, 1, y - 6, 'm'); f.rect(22, y, 2, 2, 'y')
    if off:
        f.a = f.a * .1
        for x in (8, 14): f.rect(x - 1 if f.i < 34 else x, 16 if f.i < 34 else 15, 3 if f.i < 34 else 2, 1 if f.i < 34 else 2, 'w')
        if f.on(20, 34): f.text(20 + f.i % 5 // 3, 12 - (f.i - 20) // 4, 'Z', 'l')
        if f.on(28, 34): f.rect(27, 25, 2, 1, 'r'); f.rect(30, 25, 1, 1, 'r')

@gif(66)
def studio(f):
    "Mars, take 14."
    fall = f.k(0, 0, 24, 0, 32, 32, 56, 32, 63, 0)
    f.rover(-6, 0, f.st(0, 'happy', 24, 'wide', 34, 'dead', 40, 'flat', 58, 'happy'), arm='up' if f.i < 20 else 'rest', shadow=0)
    f.a.copy()
    if fall:
        back = scenery(False)
        f.rect(0, 0, 32, 32, '2c3246'); [f.rect(x, 0, 1, 26, '3a425c') for x in range(3, 32, 7)]; f.rect(0, 26, 32, 6, '50586e')
        f.rect(26, 6, 1, 20, 's'); f.disc(26, 5, 3, 'y'); f.rect(24, 3, 5, 1, 'a')
        for y in range(fall, 32): f.a[y] = back[y - fall]
        f.rover(-6, 0, f.st(0, 'happy', 24, 'wide', 34, 'dead', 40, 'flat', 58, 'happy'))
        if fall > 28: f.drone(21, 12); f.rect(23, 18, 7, 5, 'k'); f.rect(23, 18, 7, 1, 'w'); [f.px(24 + 2 * q, 18, 'k') for q in range(3)]
        if f.on(38, 54): f.say(16, 0, 'CUT!', tail=26)

@gif(60, night=True)
def time(f):
    "Back in a second."
    here = f.i < 14 or f.i >= 40
    f.rect(1, 28, 20, 1, 'c')
    if f.on(8, 16) or f.on(36, 42):
        [f.zap(2 + 9 * q, 3, 10, 27, 'cwl'[q]) for q in range(3)]
    if here:
        old = f.i >= 40
        f.rover(-6, 0, f.st(0, 'happy', 40, 'flat', 54, 'happy'), arm=f.st(0, 'up', 10, 'rest', 44, 'up', 50, 'rest'), body='o' if f.i < 40 or f.i > 54 else 'b08470')
        if f.on(40, 54): f.spr(5, 18, ['wwwwwwwwwwww', '.wwwwwwwwww.', '..wwwwwwww..', '...wwwwww...', '....wwww....', '.....ww.....']); f.rect(6, 14, 4, 1, 'w'); f.rect(13, 14, 4, 1, 'w'); f.rect(22, 15, 1, 13, 'n'); f.rect(20, 15, 3, 1, 'n')
    else:
        for y in (0, 1): f.rect(3, 26 + y, 5, 1, 'f' if f.i % 2 else 'r'); f.rect(13, 26 + y, 5, 1, 'f' if f.i % 2 else 'r')
    if f.i < 40 : f.text(20, 2, '+1S', 'c')
    elif f.i < 54: f.text(19, 2, '99Y', 'r')

@gif(66, night=True)
def sos(f):
    "Message received."
    n = f.k(0, 0, 18, 3)
    for j, ch in enumerate('SOS'[:n]): f.text(18 + j * 4, 24, ch, 'e')
    f.rover(-9, 0, f.st(0, 'open', 18, 'happy', 24, 'star', 44, 'wide', 50, 'dead', 62, 'open'), arm=f.st(0, 'out', 18, 'up', 44, 'rest'), ly=-1 if f.on(22, 46) else 0)
    x = f.k(22, -12, 48, 34);
    if f.on(22, 48): f.drone(x, 0)
    if f.on(34, 64):
        y = f.k(34, 6, 46, 12); f.rect(17, y, 14, 9, 'w'); f.text(19, y + 2, 'LOL', 'r')
        if y < 12: f.line(17, y, 24, y - 4, 's'); f.line(30, y, 24, y - 4, 's')

@gif(60, night=True)
def boot(f):
    "Booting up."
    y = f.k(0, -30, 20, -30, 26, 0, 42, 0, 50, -30)
    sq = f.on(25, 48)
    f.text(1, 1, 'BOOT' + '.' * (f.i // 4 % 4), 'g') if f.i < 20 else None
    if sq: f.rect(5, 25, 22, 3, 'o'); f.rect(11, 26, 2, 1, 'k'); f.rect(18, 26, 2, 1, 'k'); f.rect(6, 28, 4, 1, 't'); f.rect(14, 28, 4, 1, 't'); f.rect(22, 28, 4, 1, 't')
    else: f.rover(0, 0, f.st(0, 'open', 8, 'happy', 18, 'wide', 48, 'dizzy', 56, 'open'), ly=-1 if f.on(16, 25) else 0)
    if y > -30:
        f.rect(7, y - 4, 11, 22, 'n'); f.rect(7, y + 14, 19, 8, 'n'); f.rect(6, y + 22, 21, 3, 'N'); f.rect(7, y + 3, 11, 2, 'q')
        for q in range(3): f.rect(16, y + 6 + q * 3, 4, 1, 'e')
    f.dust(5, 27, f.i - 26, 9); f.dust(27, 27, f.i - 26, 9)

@gif(80)
def hole(f):
    "Mars is a loop."
    op = f.on(10, 68)
    if f.i < 14: y = 0
    elif f.i < 62: y = (((f.i - 14) * 5) + 34) % 68 - 34
    else: y = f.k(62, -34, 69, 0)
    e = f.st(0, 'open', 10, 'wide', 34, 'flat', 46, 'shut', 62, 'wide', 70, 'dizzy', 76, 'open')
    mouth = lambda X, Y: ((X - 16) / 13.5) ** 2 + ((Y - 27) / 3.4) ** 2 < 1
    if op:
        yy, xx = np.mgrid[:32, :32]; f.a[mouth(xx, yy)] = rgb('140810')
    falling = 14 <= f.i < 62
    f.rover(0, y, e, arm='up' if falling and f.i < 34 else (28, 13) if falling else 'rest', ly=1 if f.on(10, 14) else 0, shadow=not op,
            clip=(lambda X, Y: (Y < 27) | mouth(X, Y)) if falling else None)
    if f.on(40, 60): f.text(1, 1, str((f.i - 14) // 14), 'w', 'k')
