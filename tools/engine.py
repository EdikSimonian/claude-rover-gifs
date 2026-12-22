"""Tiny 32x32 scene engine for the Claude rover GIFs."""
import math, random
import numpy as np
from PIL import Image

def rgb(c):
    if isinstance(c, str):
        c = C.get(c, c)
        return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float)
    return np.array(c, float)

# one-letter colours, shared by sprites and drawing calls
C = dict(o='e07654', h='f6a078', u='a84c34', k='0a0606', t='373744', s='9696a5', m='cdcddc', p='3c5ac8',
         l='5ac8ff', w='fafaff', r='e8323c', R='8c1e2c', g='46c85a', G='1e7a3c', b='3c6ef0', B='1c2f86',
         y='ffd23c', Y='c88a1e', n='8a5a32', N='54341e', c='46dcff', i='ff78b4', I='c83c82', v='9650dc',
         V='4c2482', e='ffe6be', a='6e6e80', A='46465a', d='241c2a', f='ff8c28', q='c49a6c')

RIDGE = [16, 15, 13, 12, 11, 13, 14, 15, 14, 13, 14, 15, 16, 16, 17, 16, 16, 15, 13, 12, 11, 13, 14, 15, 14, 13, 14, 15, 16, 16, 17, 16]
def ramp(stops):
    k = sorted(stops)
    return np.array([[np.interp(y, k, [rgb(stops[q])[j] for q in k]) for j in range(3)] for y in range(32)])
DAY = dict(sky=ramp({0: '1c0c2c', 4: '3a1433', 8: '66223a', 12: '93383a', 16: 'b4503c'}), mtn=ramp({10: '451a34', 19: '6a2a38'}),
           ridge='8e3c40', hor='e07c48', gnd=ramp({21: '9c4228', 31: '6c2822'}), spk='48181c', hi='b45a34')
NIGHT = dict(sky=ramp({0: '050a20', 5: '111238', 10: '2a1a50', 16: '5c2a62'}), mtn=ramp({10: '1b1234', 19: '301a42'}),
             ridge='54386e', hor='a2524a', gnd=ramp({21: '6e2e34', 31: '471c2a'}), spk='2a101e', hi='85424a')
SPECKS = [(3, 29), (9, 30), (15, 31), (20, 28), (28, 30), (24, 29), (1, 25), (30, 24)]
STARS = [(2, 2), (7, 5), (12, 1), (18, 3), (25, 2), (29, 6), (23, 8), (4, 9), (15, 7), (30, 11), (9, 11)]

def scenery(night=False, scroll=0, sun=True, mountains=True, stars=0):
    P = NIGHT if night else DAY
    a = P['sky'].copy()[:, None, :].repeat(32, 1)
    yy, xx = np.mgrid[:32, :32]
    if night:
        d = abs((yy - 1.5) + (xx - 16) * .42)
        a += np.where(d < 1.2, 1, np.where(d < 2.8, .5, 0))[..., None] * np.array([15, 13, 26.])
        for j, (x, y) in enumerate(STARS):
            a[y, x] = rgb('6e5a6e' if (stars // 4 + j) % 7 == 0 else 'ffe6c8')
    else:
        for y, x0, x1 in ((3, 3, 10), (4, 7, 15), (8, 16, 21), (9, 1, 6)):
            a[y, x0:x1] += np.array([20, 9, 7.])
        if sun:
            d = np.hypot(yy - 5, xx - 25)
            a += np.where(d < 2.9, 1, np.where(d < 4.6, .55, np.where(d < 6.8, .25, 0)))[..., None] * np.array([70, 42, 22.])
            for y in (4, 5, 6):
                for x in (24, 25, 26):
                    a[y, x] = rgb('fff2cc' if (x, y) == (25, 5) else 'ffd08a' if y == 5 or x == 25 else 'd98a56')
    if mountains:
        for x in range(32):
            r = RIDGE[(x + scroll // 4) % 32]
            a[r:20, x] = P['mtn'][r:20]
            a[r, x] = rgb(P['ridge'])
    a[20] = rgb(P['hor'])
    a[21:] = P['gnd'][21:, None, :]
    for x, y in SPECKS:
        x = (x - scroll) % 32
        a[y, x] = rgb(P['spk'])
        if y < 31: a[y + 1, x] = rgb(P['hi'])
    return a

FONT = {k: v.split('/') for k, v in dict(
    A='.#./#.#/###/#.#/#.#', B='##./#.#/##./#.#/##.', C='.##/#../#../#../.##', D='##./#.#/#.#/#.#/##.', E='###/#../##./#../###',
    F='###/#../##./#../#..', G='.##/#../#.#/#.#/.##', H='#.#/#.#/###/#.#/#.#', I='#/#/#/#/#', J='..#/..#/..#/#.#/.#.', K='#.#/#.#/##./#.#/#.#',
    L='#../#../#../#../###', M='#...#/##.##/#.#.#/#...#/#...#', N='#..#/##.#/#.##/#..#/#..#', O='###/#.#/#.#/#.#/###', P='###/#.#/###/#../#..',
    Q='###/#.#/#.#/###/..#', R='##./#.#/##./#.#/#.#', S='.##/#../.#./..#/##.', T='###/.#./.#./.#./.#.', U='#.#/#.#/#.#/#.#/###', V='#.#/#.#/#.#/#.#/.#.',
    W='#...#/#...#/#.#.#/##.##/#...#', X='#.#/#.#/.#./#.#/#.#', Y='#.#/#.#/.#./.#./.#.', Z='###/..#/.#./#../###').items()}
FONT.update({k: v.split('/') for k, v in {
    '0': '###/#.#/#.#/#.#/###', '1': '.#/##/.#/.#/.#', '2': '###/..#/###/#../###', '3': '###/..#/.##/..#/###', '4': '#.#/#.#/###/..#/..#',
    '5': '###/#../###/..#/###', '6': '###/#../###/#.#/###', '7': '###/..#/..#/.#./.#.', '8': '###/#.#/###/#.#/###', '9': '###/#.#/###/..#/###',
    '!': '#/#/#/./#', '?': '##./..#/.#./.../.#.', '.': '././././#', ':': './#/./#/.', '+': '.../.#./###/.#./...', '=': '.../###/.../###/...',
    '-': '.../.../###/.../...', '%': '#.#/..#/.#./#../#.#', ' ': '../../../../..', "'": '#/#/././.', '(': '.#/#./#./#./.#', '<': '..#/.#./#../.#./..#',
    '>': '#../.#./..#/.#./#..', '*': '.../#.#/.#./#.#/...', '/': '..#/..#/.#./#../#..', '$': '.##/##./.##/##./.#.'}.items()})

def textw(s): return sum(len(FONT[ch][0]) + 1 for ch in s) - 1

DRONE = ['..bbbbb..', '...yyy...', '..s...s..', '.s.....s.']
MINI = ['.m..m', '.s..s', 'ooooo', 'okoko', 'uuuuu', 't.t.t']
HEART = ['r.r', 'rrr', '.r.']
SPARK = ['.y.', 'ywy', '.y.']
ROCK = ['..aaa..', '.asaaa.', 'asaaaaA', 'aaaaaAA', 'AaaaAAA']

class Frame:
    def __init__(s, i, n, night=False):
        s.i, s.n, s.night = i, n, night
        s.a = scenery(night, stars=i)
    # -- timing -----------------------------------------------------------
    def k(s, *kv, ease=False):
        """piecewise-linear key frames: k(0,x0, 10,x1, ...) -> int"""
        return int(round(s.kf(*kv)))
    def kf(s, *kv): return float(np.interp(s.i, kv[::2], kv[1::2]))
    def st(s, *kv):
        """held key frames: st(0,'open', 8,'wide', ...)"""
        r = kv[1]
        for t, v in zip(kv[::2], kv[1::2]):
            if s.i >= t: r = v
        return r
    def on(s, a, b): return a <= s.i < b
    # -- drawing ----------------------------------------------------------
    def px(s, x, y, c, al=1.):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < 32 and 0 <= y < 32: s.a[y, x] = s.a[y, x] * (1 - al) + rgb(c) * al
    def rect(s, x, y, w, h, c, al=1.):
        x, y, w, h = (int(round(v)) for v in (x, y, w, h))
        if w <= 0 or h <= 0: return
        q = s.a[max(0, y):max(0, y + h), max(0, x):max(0, x + w)]
        q[:] = q * (1 - al) + rgb(c) * al
    def box(s, x, y, w, h, c, fill=None):
        if fill: s.rect(x, y, w, h, fill)
        s.rect(x, y, w, 1, c); s.rect(x, y + h - 1, w, 1, c); s.rect(x, y, 1, h, c); s.rect(x + w - 1, y, 1, h, c)
    def line(s, x0, y0, x1, y1, c):
        n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
        for j in range(n + 1): s.px(x0 + (x1 - x0) * j / n, y0 + (y1 - y0) * j / n, c)
    def disc(s, x, y, r, c, al=1.):
        yy, xx = np.mgrid[:32, :32]
        m = (xx - x) ** 2 + (yy - y) ** 2 <= r * r + r * .4
        s.a[m] = s.a[m] * (1 - al) + rgb(c) * al
    def ring(s, x, y, r, c):
        yy, xx = np.mgrid[:32, :32]
        s.a[abs(np.hypot(xx - x, yy - y) - r) < .55] = rgb(c)
    def spr(s, x, y, rows, pal=None, flip=False, vflip=False):
        for j, row in enumerate(rows[::-1] if vflip else rows):
            for q, ch in enumerate(row[::-1] if flip else row):
                if ch != '.': s.px(x + q, y + j, (pal or {}).get(ch, ch))
    def text(s, x, y, t, c='w', bg=None):
        if bg: s.rect(x - 1, y - 1, textw(t) + 2, 7, bg)
        for ch in t:
            g = FONT[ch]
            s.spr(x, y, [r.replace('#', '@') for r in g], {'@': c})
            x += len(g[0]) + 1
    def say(s, x, y, t, c='k', bg='w', tail=None):
        """speech bubble; tail = x of the little pointer"""
        w = textw(t) + 4
        assert x + w <= 33, (t, x + w)
        s.rect(x + 1, y, w - 2, 9, bg); s.rect(x, y + 1, w, 7, bg)
        if tail is not None: s.px(tail, y + 9, bg); s.px(tail + 1, y + 9, bg); s.px(tail, y + 10, bg)
        s.text(x + 2, y + 2, t, c)
    def sweat(s, x=0, y=0): s.px(18 + x, 13 + y + s.i // 2 % 3, 'c')
    def dim(s, f, c='k'): s.a = s.a * f + rgb(c) * (1 - f)
    def dust(s, x, y, t, n=7, c='d98a56', spread=1.):
        """puff that starts at t=0 and is gone by t=8"""
        if not 0 <= t < 8: return
        rnd = random.Random(n)
        for _ in range(n):
            a = rnd.uniform(-math.pi, 0); v = rnd.uniform(.5, 1.3) * spread
            s.px(x + math.cos(a) * v * t, y + math.sin(a) * v * t * .7 + t * t * .05, c, 1 - t / 9)
    def confetti(s, t, n=26, seed=3):
        if t < 0: return
        rnd = random.Random(seed)
        for _ in range(n):
            x = rnd.randrange(32); y = -rnd.randrange(24) + t * rnd.uniform(.8, 1.4)
            s.px(x + math.sin(t * .5 + x), y, rnd.choice('rygcivf'))
    def zap(s, x0, y0, x1, y1, c='c'):
        rnd = random.Random(s.i); p = (x0, y0)
        for j in range(1, 5):
            q = (x0 + (x1 - x0) * j / 4 + rnd.randint(-1, 1) * (j < 4), y0 + (y1 - y0) * j / 4 + rnd.randint(-1, 1) * (j < 4))
            s.line(*p, *q, c); p = q
    def fire(s, x, w, h, base=28, seed=0):
        rnd = random.Random(s.i // 2 * 31 + seed)
        for q in range(w):
            f = int(h * (.5 + .5 * rnd.random()) * (.6 + .4 * math.sin(math.pi * (q + .5) / w)))
            for j in range(f): s.px(x + q, base - 1 - j, 'y' if j < f * .35 else 'f' if j < f * .75 else 'r')
    # -- actors -----------------------------------------------------------
    def rover(s, x=0, y=0, eyes='open', arm='rest', lx=0, ly=0, w=0, dish=1, cam=1, wheels=1, hull=1, shadow=1, body='o', hflip=False,
              vflip=False, clip=None, lens='l', al=1., mast=0, pal=None):
        """x=0 centres it; x=-6 leaves room on the right. arm: rest/up/out/down/(hx,hy)"""
        keep, s.a = s.a, np.full((32, 32, 3), -1.)
        hi, un = {'o': ('h', 'u')}.get(body, (body, body))
        if cam:
            s.rect(21, 7 - mast, 1, 6 + mast, 's'); s.rect(19, 4 - mast, 4, 3, 'm'); s.px(19, 5 - mast, 't'); s.px(22, 5 - mast, lens)
        if dish:
            s.rect(10, 8, 5, 1, 'm'); s.px(11, 9, 'm'); s.px(13, 9, 'm'); s.px(12, 10, 's'); s.px(12, 11, 's')
        if hull:
            s.rect(11, 12, 5, 1, 'p')
            s.rect(9, 13, 16, 6, body); s.rect(10, 13, 14, 1, hi); s.rect(9, 19, 16, 2, un); s.rect(7, 15, 2, 2, body)
            ax = {'rest': (26, 15), 'up': (27, 11), 'out': (29, 15), 'down': (28, 22)}.get(arm, arm)
            if ax:
                hx, hy = ax
                s.rect(25, 15, hx - 24, 2, body)
                if hy < 15: s.rect(hx - 1, hy, 2, 16 - hy, body)
                if hy > 16: s.rect(hx - 1, 15, 2, hy - 14, body)
            s.eyes(eyes, lx, ly)
        if wheels:
            s.rect(10, 21, 13, 1, 'd')
            for q in range(10, 23): s.px(q, 22, 's' if q % 2 == 0 else 't')
            for j, cx in enumerate((11, 17, 23)): s.wheel(cx, 25, w + j)
        spr, s.a = s.a, keep
        if hflip: spr = spr[:, ::-1]
        if vflip: spr = spr[::-1]
        m = spr[..., 0] >= 0
        if clip is not None:
            yy, xx = np.mgrid[:32, :32]; m &= clip(xx + x, yy + y)
        if shadow and hull and y <= 1 and not vflip:
            q = min(6, max(0, -y) // 2); al2 = max(.12, .42 - .04 * max(0, -y))
            if y > -14:
                s.rect(x + 8 + q, 28, 18 - 2 * q, 1, 'k', al2)
                if y >= 0: s.rect(x + 12, 29, 10, 1, 'k', .16)
        s.blit(spr, m, x, y, al)
    def blit(s, spr, m, x, y, al=1.):
        for yy, xx in zip(*np.nonzero(m)):
            Y, X = yy + int(y), xx + int(x)
            if 0 <= Y < 32 and 0 <= X < 32: s.a[Y, X] = s.a[Y, X] * (1 - al) + spr[yy, xx] * al
    def wheel(s, cx, cy, ph=0, c='t'):
        s.rect(cx - 1, cy - 2, 3, 5, c); s.rect(cx - 2, cy - 1, 5, 3, c)
        s.rect(cx - 1, cy - 2, 3, 1, '4b4b5e'); s.rect(cx - 1, cy + 2, 3, 1, '2b2b3a')
        for d in (-1, 0, 1):
            dx, dy = [(0, d), (d, d), (d, 0), (d, -d)][ph % 4]; s.px(cx + dx, cy + dy, 'm')
    def eyes(s, e, lx=0, ly=0):
        for x in (14, 20):
            x += lx; y = 15 + ly
            if e == 'open': s.rect(x, y, 2, 2, 'k')
            elif e == 'wide': s.rect(x, y - 1, 2, 4, 'k')
            elif e == 'shut': s.rect(x - (x < 18 + lx), y + 1, 3, 1, 'k')
            elif e == 'flat': s.rect(x - 1, y, 4, 1, 'k'); s.rect(x, y + 1, 2, 1, 'k')
            elif e == 'happy': s.spr(x - 1, y, ['.kk.', 'k..k'])
            elif e == 'sad': s.spr(x - 1, y, ['k..k', '.kk.'])
            elif e == 'dead': s.spr(x - 1, y - 1, ['k.k', '.k.', 'k.k'])
            elif e == 'heart': s.spr(x - 1, y - 1, HEART)
            elif e == 'star': s.spr(x - 1, y - 1, ['.y.', 'yyy', '.y.'])
            elif e == 'angry': s.rect(x, y, 2, 2, 'k'); s.px(x - 1 if x < 18 + lx else x + 2, y - 1, 'k'); s.px(x if x < 18 + lx else x + 1, y - 1, 'k')
            elif e == 'dizzy':
                s.rect(x - 1, y - 1, 4, 4, 'w'); q = [(0, 0), (1, 0), (1, 1), (0, 1)][s.i // 2 % 4]; s.px(x + q[0], y + q[1], 'k')
            elif e == 'wink': s.rect(x, y, 2, 2, 'k') if x < 18 + lx else s.rect(x - 1, y + 1, 3, 1, 'k')
            elif e == 'dollar': s.spr(x - 1, y - 1, ['.gg', 'gg.', '.gg', 'gg.'])
    def drone(s, x, y, flip=0, body=None):
        """9 wide, 6 tall, (x,y) = top-left"""
        x, y = int(round(x)), int(round(y)); r = (s.i + flip) % 2
        s.rect(x + r, y, 9 - 2 * r, 1, 'm'); s.rect(x + 1 - r, y + 1, 7 + 2 * r, 1, '8c8c9e')
        s.spr(x, y + 2, DRONE, {'b': '3250d2', **(body or {})})
    def mini(s, x, y, eyes=True): s.spr(x, y, MINI if eyes else [q.replace('k', 'o') if 'kok' in q else q for q in MINI])

GIFS = {}
def gif(n, ms=90, night=False):
    def deco(fn):
        name = fn.__name__.strip('_')
        assert name not in GIFS, name
        GIFS[name] = (fn, n, ms, night)
        return fn
    return deco

def render(name):
    fn, n, ms, night = GIFS[name]
    out = []
    for i in range(n):
        f = Frame(i, n, night); fn(f)
        out.append(np.clip(np.round(f.a), 0, 255).astype(np.uint8))
    # fold repeated frames into longer ones
    F, D = [out[0]], [ms]
    for a in out[1:]:
        if (a == F[-1]).all(): D[-1] += ms
        else: F.append(a); D.append(ms)
    return np.array(F), D

def save(path, F, D, scale=1):
    u, inv = np.unique(F.reshape(-1, 3), axis=0, return_inverse=True)
    def frame(ix, pal):
        im = Image.fromarray(ix.reshape(32, 32).astype(np.uint8).repeat(scale, 0).repeat(scale, 1)); im.putpalette(pal.astype(np.uint8).tobytes()); return im
    if len(u) <= 256: ims = [frame(ix, u) for ix in inv.reshape(len(F), -1)]
    else:
        ims = []
        for f in F:
            sh = 0
            while True:
                q = 1 << sh; g = np.minimum(255, (f.reshape(-1, 3).astype(int) + q // 2) // q * q) if sh else f.reshape(-1, 3)
                v, ix = np.unique(g, axis=0, return_inverse=True)
                if len(v) <= 256: break
                sh += 1
            ims.append(frame(ix, v))
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=D, loop=0, disposal=1, optimize=False)
