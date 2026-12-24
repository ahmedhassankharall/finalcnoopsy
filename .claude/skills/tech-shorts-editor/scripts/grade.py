"""Colour grade of the speaker, separate for skin and for the rest (hair, shirt).

base    black point per channel from the hair, white from the shirt: haze gone, hair black, shirt in its real colour
skin    own soft curve + natural skin, less yellow: tone 1 = the one the user approved ("perfect"), 2 and 3 are paler; None = base only
clothes "base", or "soft" = the light look of the first version (the pink shirt of the V80 video)

params(x, c, ...) measures one raw frame (x: RGB 0..1, c: class map), apply(x, q, prob) grades a frame.
Classes of the person model: 0 background, 1 hair, 2 body skin, 3 face skin, 4 clothes, 5 other.
"""
import numpy as np
from PIL import Image, ImageFilter
W3 = np.array([.299, .587, .114], np.float32)
SKIN_Q = [5, 25, 50, 75, 95]
TONES = {1: ([.130, .365, .510, .610, .695], (.140, -.118)),   # brightness of the skin at these percentiles, R-Y and B-Y of the lit skin
         2: ([.140, .400, .555, .655, .735], (.138, -.108)),
         3: ([.150, .435, .600, .700, .770], (.134, -.100))}

def base(x, q):
    k = .018 if q["g"] < 1 else .028; lo = np.array(q["lo"], np.float32)
    y = np.clip(np.clip((x - lo) / (q["hi"] - lo), 0, 1) ** q["g"] * np.array(q["gain"], np.float32), 0, 1); y = y - k * np.sin(2 * np.pi * y)
    l = (y @ W3)[..., None]; return np.clip(l + (y - l) * q["sat"], 0, 1)

def soft(x): return np.clip((x + .02 - .5) * 1.06 + .5, 0, 1) ** (1 / 1.25)

def skin(x, s):
    l = x @ W3; L = np.interp(l, s["x"], s["y"]); h = np.clip(1 - l / .5, 0, 1)     # the haze tints the shadows most
    u = (x[..., 0] - l - s["haze"][0] * h) * s["k"][0]; v = (x[..., 2] - l - s["haze"][1] * h) * s["k"][1]
    r = s["ratio"]; v = np.where(v < u * r, v + .65 * (u * r - v), v)                  # only what is yellower than the target moves to it (lips stay)
    lim = lambda z, m: m * np.tanh(z / m)                                              # neck and fingers never turn yellow or orange
    u, v = lim(u, .30), lim(v, .26); return np.clip(np.stack([L + u, L - (W3[0] * u + W3[2] * v) / W3[1], L + v], -1), 0, 1)

def mono(X, Y, g):
    """monotone cubic (Fritsch-Carlson)"""
    X, Y = np.asarray(X, float), np.asarray(Y, float); h = np.diff(X); d = np.diff(Y) / h; m = np.zeros(len(X)); m[0], m[-1] = d[0], d[-1]
    w1, w2 = 2 * h[1:] + h[:-1], h[1:] + 2 * h[:-1]; ok = d[:-1] * d[1:] > 0; m[1:-1][ok] = ((w1 + w2)[ok] / (w1[ok] / d[:-1][ok] + w2[ok] / d[1:][ok]))
    i = np.clip(np.searchsorted(X, g, "right") - 1, 0, len(h) - 1); t = (g - X[i]) / h[i]
    return (2*t**3 - 3*t**2 + 1) * Y[i] + (t**3 - 2*t**2 + t) * h[i] * m[i] + (3*t**2 - 2*t**3) * Y[i+1] + (t**3 - t**2) * h[i] * m[i+1]

def curve(l, black, goal):
    """smooth monotone curve through the measured skin levels"""
    p = np.percentile(l, SKIN_Q); X = np.concatenate([[0, min(black, p[0] - .03)], p, [1]]); Y = np.concatenate([[0, .03], goal, [.95]])
    X = np.maximum.accumulate(X + np.arange(len(X)) * 1e-4); g = np.linspace(0, 1, 65); return g.tolist(), mono(X, Y, g).clip(0, 1).tolist()

def params(x, c, own_skin=True, clothes="base", tint=.45, warm=.255, tone=1):
    hair, sk = x[c == 1], x[c == 3]; lo = np.percentile(hair, 4, axis=0) * .93; hi = max(np.percentile(x[c > 0] @ W3, 99.7), .80)
    y = np.clip((sk - lo) / (hi - lo), 1e-4, 1); g = float(np.clip(np.log(.455) / np.log(float(np.median(y @ W3))), .7, 2.2))
    t = np.clip(np.median(y, axis=0), 1e-3, 1) ** g; z = np.array([.625, .435, .335]) / t; q = dict(lo=lo.tolist(), hi=float(hi), g=g, gain=(1 + (z / z.mean() - 1) * tint).tolist(), sat=1.0, clothes=clothes, skin=None)
    m = np.median(base(sk[None], q)[0], axis=0); q["sat"] = float(np.clip(warm / max(.05, m[0] - m[2]), .5, 1.2))
    if own_skin:
        l = sk @ W3; k = np.percentile(hair, 4, axis=0); hz = (float(k[0] - k @ W3), float(k[2] - k @ W3)); X, Y = curve(l, float(k @ W3), TONES[tone][0]); s = dict(x=X, y=Y, haze=hz, k=[1.0, 1.0], ratio=TONES[tone][1][1] / TONES[tone][1][0]); t = l > np.percentile(l, 40)
        for i, ch in ((0, 0), (1, 2)):
            z = np.median((sk[:, ch] - l - hz[i] * np.clip(1 - l / .5, 0, 1))[t]); s["k"][i] = float(np.clip(TONES[tone][1][i] / z, .6, 1.6))
        q["skin"] = s
    return q

def soft_mask(p, w, h, y0, blur=9, low=0):
    """class probability of the 256 px person model as a soft full-size mask (its crop is 1080 x 1080 from row y0)"""
    m = Image.new("L", (w, h)); m.paste(Image.fromarray((p * 255).clip(0, 255).astype(np.uint8)).resize((1080, 1080), Image.BICUBIC), (0, y0))
    if y0 + 1080 < h: m.paste(m.crop((0, y0 + 1079, w, y0 + 1080)).resize((w, h - y0 - 1080)), (0, y0 + 1080))
    o = np.asarray(m.filter(ImageFilter.GaussianBlur(blur)), np.float32) / 255
    if low: t = np.clip((np.arange(h) - y0 - 480) / 80, 0, 1)[:, None]; o = o * (1 - t) + np.asarray(m.filter(ImageFilter.GaussianBlur(low)), np.float32) / 255 * t      # below the mouth: no line inside the beard
    return o[..., None]

def apply(x, q, prob=None, y0=0, k=None):
    """k: optional boolean mask, returns only those pixels"""
    h, w = x.shape[:2]; k = np.ones((h, w), bool) if k is None else k; z = x[k]; o = base(z, q)
    if prob is not None:
        if q["clothes"] == "soft": o = o + (soft(z) - o) * soft_mask(prob[..., 4], w, h, y0, 5)[k]
        if q["skin"]: o = o + (skin(z, q["skin"]) - o) * soft_mask(prob[..., 2] + prob[..., 3], w, h, y0, 9, 26)[k]
    return o
