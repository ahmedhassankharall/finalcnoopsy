"""Clean cut-out edges of the speaker: no chair, no bits of the old room, no light rim of the old wall around the hair.
Ears, jaw and neck come from a face-parsing model (FACE_MODEL, see `parse`), hair from brightness against the white wall, shirt from the matting model.
refine(img, a, prob, y0, ty, face, plate) -> (rgb, alpha); img = recorded frame 0..1 (not graded), a = alpha of the matting model,
prob = class probabilities of the person model (256 px, crop 1080 x 1080 from row y0), ty = top of the head, face = result of `parse`, plate = (empty room, known) or None."""
import cv2
import numpy as np
cv2.setNumThreads(1)
LUM = np.array([.299, .587, .114], np.float32)
ramp = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)
K = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
def blur(x, s):
    if s < 6: return cv2.GaussianBlur(x, (0, 0), s)
    h, w = x.shape[:2]; return cv2.resize(cv2.GaussianBlur(cv2.resize(x, (w // 4, h // 4), interpolation=cv2.INTER_AREA), (0, 0), s / 4), (w, h), interpolation=cv2.INTER_LINEAR)

def guided(I, p, r, eps):
    """edge-aware smoothing: moves the border of p to the real border in I"""
    box = lambda x: cv2.blur(x, (2 * r + 1, 2 * r + 1)); mi, mp = box(I), box(p); a = (box(I * p) - mi * mp) / (box(I * I) - mi * mi + eps); b = mp - a * mi
    return np.clip(box(a) * I + box(b), 0, 1)

GROUPS = dict(face=(1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14), ear=(7, 8), hair=(17,), cloth=(16,))
def parse(ses, img, ty, cx, size=880, raw=None):
    """face, ears, hair and cloth probabilities in full-frame size. Model: resnet34.onnx of github.com/yakhyo/face-parsing (release "weights", BiSeNet, 19 CelebAMask classes); raw = small result of an earlier run"""
    h, w = img.shape[:2]; x0, y0 = int(np.clip(cx - size / 2, 0, w - size)), int(np.clip(ty - 60, 0, h - size)); o = {}
    if raw is None:
        z = cv2.resize(img[y0:y0 + size, x0:x0 + size], (512, 512), interpolation=cv2.INTER_AREA)
        y = ses().run(["output"], {"input": ((z - np.array([.485, .456, .406], np.float32)) / np.array([.229, .224, .225], np.float32)).transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
        y = np.exp(y - y.max(0)); y /= y.sum(0); raw = np.stack([(y[list(k)].sum(0) * 255).round() for k in GROUPS.values()]).astype(np.uint8)
    for n, m_ in zip(GROUPS, raw): m = np.zeros((h, w), np.float32); m[y0:y0 + size, x0:x0 + size] = cv2.resize(m_.astype(np.float32) / 255, (size, size), interpolation=cv2.INTER_CUBIC).clip(0, 1); o[n] = m
    o["box"] = (x0, y0, size); return o, raw

_MEM = {}                                              # picture and alpha of the frame before, ear rows of the last frames
def ear_tops(ear, face, ty, sure=False, hint=None):
    """(middle column, ear row left, ear row right), steadied over the last frames"""
    c = np.where((face[ty + 250:ty + 520] > .5).any(0))[0]; mid = int(np.median(c)) if len(c) else ear.shape[1] // 2; R = []
    for m in (ear[ty + 230:ty + 640, :mid], ear[ty + 230:ty + 640, mid:]):
        r = np.where((m > .5).sum(1) > 3)[0]; R.append((230 + int(r[0]), 230 + int(r[-1])) if len(r) > 40 else None)
    T = [r[0] if r else None for r in R]
    if None not in R:                                  # of an ear that is nearly hidden the model often sees only the lower half: the lower ends of both ears tell how much the head is tilted, so where its top must be
        for i in (0, 1):
            est = R[1 - i][0] + R[i][1] - R[1 - i][1]
            if R[i][0] > est + 15: T[i] = max(est, R[1 - i][0] - 60)
        if abs(T[0] - T[1]) > 100: T[int(T[1] > T[0])] = None
    F = _MEM.setdefault("has", []); F.append([t is not None for t in T]); del F[:-9]
    k = [t for t in T if t is not None]; d = float(np.mean(k)) if k else 340.; L = _MEM.setdefault("ears", []); L.append([(d if hint is None or not k else hint(i, d)) if t is None else t for i, t in enumerate(T)]); del L[:-9]
    T = np.median(np.array(L), 0); return mid, ty + float(T[0]), ty + float(T[1])

def sidewise(M, mid, sg, r0, r1, n=330):
    """rows r0..r1 of M seen from the middle of the face outwards (column = distance from the middle)"""
    return M[r0:r1][:, np.clip(mid + sg * np.arange(n), 0, M.shape[1] - 1)]
last = lambda M: np.where(M.any(1), M.shape[1] - 1 - M[:, ::-1].argmax(1), -1).astype(np.float32)          # outermost column that is true, -1 = none
def med(x, k): return np.array([np.median(x[max(0, i - k):i + k + 1]) for i in range(len(x))], np.float32)

def whole_ear(skin, ear, red, mid, ty):
    """the face model often misses the upper half of an ear in front of a dark chair. Skin is much redder than chair, wall and hair: what is skin-coloured right outside the model's outline belongs to the ear"""
    skin, ear = skin.copy(), ear.copy(); h, w = skin.shape; r0, r1 = ty + 270, min(h - 60, ty + 560); done = []
    for sg in (-1, 1):
        q = np.arange(330)[None]; S_, E_ = sidewise(skin, mid, sg, r0, r1) > .5, sidewise(ear, mid, sg, r0, r1) > .5; er = np.where(E_.sum(1) > 3)[0]
        if len(er) < 40: done.append(0); continue
        xs = med(last(S_), 4); c = sidewise(red, mid, sg, r0, r1) > .5; c &= (q <= xs[:, None] + 36) & (q > 60); xc = med(last(c), 5); t0 = int(er[0]); up_ = (xc - xs)[max(0, t0 - 45):max(1, t0 - 5)]          # just above the part of the ear the model has found
        miss = np.zeros(len(xs), bool)
        if len(up_) > 20 and up_.mean() > 4.5 and (xs[max(0, t0 - 45):t0] > 60).all():
            g = 0; j = t0 + 8
            while j > max(0, t0 - 95) and g < 6: k = xc[j] - xs[j] > 3.5; miss[j] = k; g = 0 if k or j > t0 - 5 else g + 1; j -= 1
        done.append(int(miss.sum()))
        if miss.sum() < 16: continue
        i = np.where(miss)[0]; i = i[(i > np.median(i) - 110) & (i < np.median(i) + 110)]; z = slice(int(i[0]), int(i[-1]) + 1); x = np.convolve(np.pad(np.maximum(xc, xs)[z], 5, "edge"), np.ones(11) / 11, "valid")
        side = (np.arange(w) - mid) * sg; add = np.zeros((h, w), np.float32); add[r0 + z.start:r0 + z.stop] = ramp(x[:, None] + 1 - side[None], -1, 1) * (side[None] > 40); add = blur(cv2.morphologyEx(np.maximum(add, (skin > .5) * (side[None] > 40)).astype(np.float32), cv2.MORPH_OPEN, K(21)), 1.5)
        lim = np.zeros((h, 1), np.float32); lim[r0 + z.start:r0 + z.stop] = 1; add = add * cv2.blur(lim, (1, 9)); ear = np.maximum(ear, add * (side[None] > 40) * (skin < .5) * (red > .4)); skin = np.maximum(skin, add)
    return skin, ear, done

def coloured_ear(pink, l, ear, cheek, mid, sg, ty, full, out):
    """colourful room: the face model only tells roughly where the ear is (it takes a wooden post for an ear). The ear is pinkish (0.10 to 0.16), wood and walls are not (below 0.07): row by row from the cheek outwards,
    over the dark sideburn, up to the first clear border. Width and height change slowly from frame to frame, so it never blinks. Writes into full (head up to the edge of the ear) and out (ear)"""
    h, w = pink.shape; r0, r1 = ty + 230, min(h - 60, ty + 620); q = np.arange(330)[None]; P, E_, C_, L_ = (sidewise(m, mid, sg, r0, r1) for m in (pink, ear, cheek, l)); k = "pink%d" % sg; M = _MEM.get(k); rr = np.where((E_ > .3).sum(1) > 2)[0]; n = len(P); i = np.arange(n)
    if len(rr) > 40: lo, hi = int(rr[0]), int(rr[-1])
    elif M: lo, hi = int(M["a"]), int(M["b"])
    else: return
    xk = med(last(C_ > .5), 4); band = (q > xk[:, None] + 3) & (q < xk[:, None] + 26) & (L_ > .3) & (i[:, None] >= lo) & (i[:, None] <= hi); lev = float(np.clip(np.percentile(P[band], 80), .09, .15)) if band.sum() > 200 else .11
    wl = med(np.array([np.median(P[z, min(290, int(xk[z]) + 40):min(329, int(xk[z]) + 62)]) for z in i], np.float32), 12); thr = np.clip(wl + .5 * (lev - wl), .05, .082)[:, None]          # half way between the ear and what is behind it
    bad = (P <= thr) & (L_ > .36); stop = bad & np.roll(bad, -1, 1) & np.roll(bad, -2, 1) & (q >= xk[:, None] + 1) & (q < 326); stop = np.where(stop.any(1), stop.argmax(1), 329); c = (P > thr) & (L_ > .2) & (q < stop[:, None]) & (q <= xk[:, None] + 38) & (q >= xk[:, None] - 6)
    xo = last(c); wd = np.where((xo > 60) & (xk > 60), np.maximum(xo - xk, 0), 0); wd = med(wd, 6); wd[:max(0, lo - 12)] = 0; wd[hi + 13:] = 0
    on = np.convolve(np.pad((wd > 3.5).astype(np.float32), 5, "edge"), np.ones(11) / 11, "valid") > .5; seg, z = (0, -1), 0          # longest piece that really stands out beyond the cheek
    while z < n:
        if on[z]:
            y = z
            while y < n and on[y]: y += 1
            if y - z > seg[1] - seg[0]: seg = (z, y)
            z = y
        else: z += 1
    found = seg[1] - seg[0] >= 34; life = (1. if found else M["life"] - .12) if M else (1. if found else 0)
    if life <= .05: _MEM.pop(k, None); return
    a, b = (float(seg[0]), float(seg[1] - 1)) if found else (M["a"], M["b"])
    if M and found: a, b = (M[u] + np.clip(v - M[u], -6, 6) * .5 for u, v in (("a", a), ("b", b))); wd = M["w"] + np.clip(wd - M["w"], -2.5, 2.5)
    elif M: wd = M["w"]
    _MEM[k] = dict(a=a, b=b, w=wd.astype(np.float32), life=life); a_, b_ = int(round(a)), min(n - 1, int(round(b))); v = np.clip(np.minimum((i - a_ + 3) / 7, (b_ + 3 - i) / 10), 0, 1); x = xk + np.convolve(np.pad(wd, 4, "edge"), np.ones(9) / 9, "valid") * life * v
    x = np.convolve(np.pad(x, 4, "edge"), np.ones(9) / 9, "valid"); side = ((np.arange(w) - mid) * sg)[None]; z = slice(r0 + max(0, a_ - 8), r0 + min(n, b_ + 9)); f = slice(z.start - r0, z.stop - r0); m = ramp(x[f, None] + .5 - side, -1.4, 1.4) * (side > 40); full[z] = np.maximum(full[z], m); out[z] = np.maximum(out[z], m * (side > np.minimum(xk + 1, x - 8)[f, None]) * (v[f, None] > .3))

def dark_run(L, xs, thr):
    """per row: first and last dark pixel outside the edge of the skin xs (skin is bright, hair dark, wall bright); -1, 329 if there is none"""
    q = np.arange(L.shape[1])[None]; D = (L < thr) & (q >= xs[:, None] - 3); d0 = np.where(D.any(1), D.argmax(1), -1); B = L >= thr; B = B & np.roll(B, -1, 1) & (q > d0[:, None]) & (d0[:, None] > 0) & (q < 328); return d0, np.where(B.any(1), B.argmax(1) - 1, 329)

def thin_strip(skin, hair, l, mid, sg, e, thr):
    """colourful room: the thin strip of hair between the temple and the wall above an ear (row e): solid from the skin to the last dark pixel. Thicker hair is left to the other rules"""
    h, w = skin.shape; r0, r1 = max(0, int(e) - 95), min(h - 60, int(e) + 24); q = np.arange(330)[None]; S_, H_, L_ = (sidewise(m, mid, sg, r0, r1) for m in (skin, hair, l)); xs = med(last(S_ > .5), 4); xh = last((H_ > .30) & (q <= xs[:, None] + 34))
    d0, xb = dark_run(L_, xs, thr); x = med(np.minimum(np.where(xh > 0, xh + 3, xs), xb.astype(np.float32)), 4); wd = x - xs
    ok = ((wd > 1.5) & (wd < 17) & (d0 > 0) & (d0 - xs < 8) & (xs > 60)).astype(np.float32); ok = np.convolve(np.pad(ok, 6, "edge"), np.ones(13) / 13, "valid"); v = ramp(ok, .3, .8) * np.interp(np.arange(len(ok)), [0, 14, len(ok) - 16, len(ok) - 1], [0, 1, 1, 0])
    M = _MEM.get("strip%d" % sg)
    if M: at = np.arange(r0, r1) - M[0]; j = np.arange(len(M[1])); px, pv = np.interp(at, j, M[1]), np.interp(at, j, M[2], left=0, right=0); x = np.where((np.abs(px - x) < 6) & (pv > .2), .5 * x + .5 * px, np.where((v < .3) & (pv > .5), px, x)); v = np.maximum(v, pv * .8)          # steady: no blinking when one frame is unclear
    _MEM["strip%d" % sg] = (r0, x.astype(np.float32), v.astype(np.float32))
    x = np.convolve(np.pad(x, 4, "edge"), np.ones(9) / 9, "valid"); side = ((np.arange(w) - mid) * sg)[None]; o = np.zeros((h, w), np.float32); o[r0:r1] = ramp(x[:, None] + .6 - side, -1.2, 1.2) * (side > 40) * v[:, None]; return o

def strip_end(l1, skin, mid, sg, r0, thr):
    """hidden ear: last row (counted from r0) where a dark strip of hair is seen between the temple and the bright wall"""
    L = sidewise(l1, mid, sg, r0 - 12, r0 + 130); xs = med(last(sidewise(skin, mid, sg, r0 - 12, r0 + 130) > .5), 4); d0, wl = dark_run(L, np.maximum(xs, 60), thr); wl = np.where((d0 > 0) & (d0 - xs < 8), np.where(wl < 329, wl, 999), 999)
    dark_ = np.array([(L[i, int(x) + 3:max(int(x) + 4, int(v) - 2)] < thr - .12).mean() if 60 < x < v - 6 else 0 for i, (x, v) in enumerate(zip(xs, np.minimum(wl, 329)))]); wall_ = np.array([(L[i, int(v) + 2:int(v) + 52] > thr).mean() if v < 270 else 0 for i, v in enumerate(wl)]); run = np.minimum.accumulate(np.where(wl < 329, wl, 329)); ok = (wl - xs > 7) & (wl - xs < 78) & (dark_ > .7) & (wall_ > .94) & (wl <= run + 4); g = 0; e = 0          # an even wall, not the mesh of the chair; hair gets narrower on its way down, the back of a chair gets wider
    if ok[:20].mean() < .6: return 0
    for i, k in enumerate(ok):
        g = 0 if k else g + 1; e = i if k else e
        if g > 5 and i > 12: break
    return max(0, e - 12)

def temple(l1, full, skin, mid, e, sg, has, thr, ty):
    """outline of the hair from its widest point down to the ear (row e). A free outline only goes inwards on its way down. Where the dark chair or its light rim is right behind the hair, the picture has no border:
    there the line of the free hair above goes on to the top of the ear. -> first row, outline, weight per row (1 = chair behind, the line counts) or None"""
    r0, r1 = max(ty + 110, e - 160), e + 9; n = r1 - r0
    if n < 60: return None
    L, S = sidewise(l1, mid, sg, r0, r1), sidewise(skin, mid, sg, r0, r1); xs, xh = last(S > .5), last(sidewise(full, mid, sg, r0, r1) > .5); br = cv2.blur((L > thr).astype(np.float32), (3, 1)) > .9; br &= np.arange(330)[None] > np.maximum(xs, 60)[:, None] + 3
    wl = med(np.where(br.any(1), br.argmax(1) - 1, 330).astype(np.float32), 3); w0 = int(np.argmax(np.where(wl[:75] < 320, wl[:75], 0))); sm = med(wl, 8); run = np.concatenate([wl[:w0], np.minimum.accumulate(np.maximum(wl, sm - 3)[w0:])]); far = (wl > run + 3.5) | (wl > xh + 11) & (xh > 60); far[:w0 + 12] = False; far[e - 3 - r0:] = far[max(0, e - 14 - r0):e - 3 - r0].any()
    st = [i for i in np.where(far)[0] if far[i:i + 6].mean() > .6 and far[i:e - 3 - r0].mean() > .75]          # from here down to the ear: single strands do not count
    if not st: return None
    rc = st[0]; k = max(1, rc - 3); f = np.arange(max(w0, k - 55), k); v = run[f] if len(f) else np.array([xh[k]]); m = float(np.clip(np.polyfit(f, v, 1)[0], -.6, 0)) if len(f) > 14 else -.2; v0 = float(np.median((v - m * (f - k))[-9:])) if len(f) else float(xh[k]); i = np.arange(n, dtype=np.float32); line = v0 + m * (i - k)
    xo = last(sidewise(skin, mid, sg, e + 12, min(l1.shape[0], e + 36)) > .5)          # outer edge of the ear, a little below its round top
    if has: xe = float(np.median(xo)) if len(xo) and (xo > 60).all() else v0; tp_ = float(np.median(xs[-5:])); xe = max(xe - 8, min(xe, tp_ + 5)) if tp_ > 60 else xe - 4          # the ear stands out a little beyond the hair above it
    if has: line = np.where(i > k, np.minimum(line, v0 + (xe - 1 - v0) * (i - k) / max(8, n - 9 - k)), line)          # never wider than the ear it ends on
    ts = med(np.where(i < n - 13, xs, -1), 4); line = np.maximum(line, np.minimum(ts + 2, v0)); c = np.where(i < k, np.minimum(run, v0 + 40), line); w_ = np.interp(i, [k - 18, k - 9, n - 7, n - 1], [0, 1, 1, 0]); far_ = (w_ > .5) & (i < n - 12) & (xh > 60)
    if far_.sum() > 6 and (np.median((xh - c)[far_]) > 26 or (np.abs(xh - c)[far_][:14] > 22).mean() > .5): return None          # the line leaves the hair the model sees: not trustworthy, the other rules decide
    return r0, c.astype(np.float32), w_.astype(np.float32)

def solid(low, rvm, pers, w, end):
    """chest and hands: the border between a hand and the shirt is not an outline, and nothing is stretched below the last row of the person model (`end`).
    Inside the body everything is solid; a hole stays only where the matting model really sees the wall (between arm and body)"""
    h, W_ = low.shape; m = np.maximum(low, ramp(blur(pers, 2), .45, .7) * rvm)
    if end < h:                                        # below the person model: the matting model alone, near the outline of the last row; the change is spread over 100 rows, so the sleeve has no step
        last = cv2.dilate(m[end - 8:end - 7], np.ones((1, 121), np.uint8)); v = ramp(np.arange(h, dtype=np.float32), end - 110, end - 10)[:, None]; m = m * (1 - v) + rvm * np.maximum(last, 1 - ramp(np.arange(h, dtype=np.float32), end - 60, end - 10)[:, None]) * v
    B = cv2.morphologyEx((m > .5).astype(np.uint8), cv2.MORPH_CLOSE, K(25)); B = cv2.copyMakeBorder(B, 1, 0, 1, 1, cv2.BORDER_CONSTANT, value=0); out = np.zeros((B.shape[0] + 2, B.shape[1] + 2), np.uint8); c = np.where(B[-1])[0]
    if len(c): B[-1, c[0]:c[-1] + 1] = 1
    cv2.floodFill(B, out, (0, 0), 2); inside = (B[1:, 1:-1] != 2).astype(np.float32); core = blur(cv2.erode(inside, K(7)), 1.5); m = np.maximum(m, core * ramp(blur(rvm, 2.5), .35, .75))
    return low * (1 - w) + m * w

def chair_corner(img, a, ty, mid):
    """the narrow gap between beard and LIGHT collar: what is as black as the chair (no red in it, a beard has more) and touches the outline is the chair; there the line of the jaw goes on smoothly down to the collar.
    The strength follows the size of the black area and the frames before, so nothing blinks. Returns what stays (1) and what goes (0), or None"""
    h, w = a.shape; A = a > .5; keep = None; r0, r1 = ty + 380, min(h - 2, ty + 800)
    if r1 - r0 < 60: return None
    for sg in (-1, 1):
        q = ~(A[r0:r1, mid:] if sg > 0 else A[r0:r1, mid::-1]); e = np.where(q.any(1), q.argmax(1), 999); i = int(np.argmin(e)); v = int(e[i]); y = r0 + i          # the corner: narrowest row between jaw and shoulder
        key_ = "corner%d" % sg; w0 = _MEM.get(key_); _MEM[key_] = .5 * (w0 or 0)
        if not 70 <= v <= 400: continue
        z = slice(max(0, y - 95), min(h, y + 50)); xs = mid + sg * np.arange(v - 64, v + 32)
        if xs.min() < 0 or xs.max() >= w: continue
        p = img[z][:, xs]; B = A[z][:, xs]; n, m = B.shape; X = np.arange(m, dtype=np.float32); L, RB = cv2.blur(p @ LUM, (3, 3)), cv2.blur(p[..., 0] - p[..., 2], (5, 5)); q = ((L < .085) & (RB < 0) & B).astype(np.uint8); q = cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        if not q.any(): continue
        d = cv2.distanceTransform(cv2.copyMakeBorder(B.astype(np.uint8), 1, 1, 1, 1, cv2.BORDER_REPLICATE), cv2.DIST_L2, 5)[1:-1, 1:-1]; k, lab = cv2.connectedComponents(q); g = np.array([0.] + [float(ramp((d[lab == j] < 3.5).mean(), .06, .16)) for j in range(1, k)], np.float32); q = (g[lab] > 0) & (d < 26); rr = np.where(q.any(1))[0]
        w1 = float(ramp((g[lab] * (d < 26)).sum(), 6, 36)); w1 = w1 if w0 is None else .5 * w0 + .5 * w1; _MEM[key_] = w1
        if w1 < .02 or len(rr) < 3 or q.sum() < 9: continue
        t0, t1 = int(rr[0]), int(rr[-1]); o = np.where((~B).any(1), (~B).argmax(1), m).astype(np.float32); lim = np.where(q.any(1), q.argmax(1), o).astype(np.float32); lim[:t1 + 1] = np.minimum(lim, o)[:t1 + 1]
        c = np.full(m, np.nan, np.float32)             # top of the collar, column by column: first light row below the black
        for u in np.where(q.any(0))[0]:
            b = int(np.where(q[:, u])[0][-1]); g = np.where(L[b:b + 45, u] > .20)[0]; c[u] = b + (g[0] if len(g) else 2)
        ok = ~np.isnan(c); c = np.interp(X, X[ok], c[ok]); c = np.convolve(np.pad(c, 3, "edge"), np.ones(7) / 7, "valid"); s0 = max(0, t0 - 26); g = np.arange(s0, t1 + 1); f = lim[s0:t1 + 1]
        f = np.array([np.median(f[max(0, u - 3):u + 4]) for u in range(len(f))]); tail = np.polyfit(np.arange(min(14, len(f))), f[-14:], 1)[0]; ext = f[-1] + min(0., tail) * np.arange(1, 11); f = np.concatenate([f, ext])          # the jaw goes on to the collar with the same slope
        f = np.convolve(np.pad(f, 7, "edge"), np.hanning(17)[1:-1] / np.hanning(17).sum(), "valid"); row = np.arange(s0, s0 + len(f)); on = row < n; row, f = row[on], f[on]; f = np.minimum(f, np.where(row <= t1, o[row] + .6, 999))
        gone = np.zeros((n, m), np.float32); gone[row] = ramp(X[None] - f[:, None], -.9, .9) * ramp(c[None] - row[:, None], -.8, .8); gone = blur(gone, .7) * np.minimum(1, blur(cv2.dilate((q | (L < .10) & (RB < .01) & ~B).astype(np.uint8), K(9)).astype(np.float32), 1.5) * 1.15) * w1          # only beside the black, inside and outside the old outline
        if keep is None: keep = np.ones((h, w), np.float32)
        t = keep[z]; t[:, xs] = np.minimum(t[:, xs], 1 - gone)
    return keep

def refine(img, a, prob, y0, ty, face, plate=None, key=True):
    h, w = a.shape; row = (np.arange(h, dtype=np.float32) - ty)[:, None]; l = img @ LUM; rvm = a = a.astype(np.float32).copy()
    small = cv2.resize(img, (w // 4, h // 4), interpolation=cv2.INTER_AREA); old = _MEM.get("small")
    if old is None or old.shape != small.shape or np.abs(old - small).mean() > .035: _MEM.clear()                        # a cut: forget the frame before
    up = lambda p: cv2.copyMakeBorder(cv2.resize(p.astype(np.float32), (1080, 1080), interpolation=cv2.INTER_CUBIC).clip(0, 1), y0, h - 1080 - y0, 0, 0, cv2.BORDER_REPLICATE)
    body, cloth = up(prob[..., 2] + prob[..., 3]), up(prob[..., 4]); hair, skin = face["hair"], face["face"]
    same = None
    if plate is not None:                              # what looks exactly like the empty room is the empty room
        bg, ok = plate; n = ok.shape[0]; d = np.abs(blur(img[:n], 1.2) - blur(bg, 1.2)).max(2); same = np.zeros((h, w), np.float32); q = np.where(ok, 1 - ramp(d, .05, .115), 0).astype(np.float32); same[:n] = cv2.medianBlur((q * 255).astype(np.uint8), 5).astype(np.float32) / 255
    i1 = blur(img, 1.2); l1 = i1 @ LUM; skin0 = skin
    black = float(np.percentile(l[(hair > .9) & (row < 200) & (row > 40)], 4)) if ((hair > .9) & (row < 200) & (row > 40)).any() else .1; z_ = slice(max(0, ty - 120), ty + 200); wall0 = float(np.percentile(l[z_][a[z_] < .02], 50)) if (a[z_] < .02).sum() > 2000 else .8; thr = black + .55 * (wall0 - black)
    if not key:                                        # colourful room (a wooden post can look like an ear): only where the matting model and the room picture agree
        g = ramp(blur(rvm, 1.0), .30, .75)
        if same is not None: same = same * (1 - ramp(blur(rvm, 2), .80, .95) * ramp(blur(np.clip(skin + hair, 0, 1), 2), .45, .75)); g = g * (1 - ramp(blur(same, 3), .25, .6))      # skin that has the colour of the wood: both models are sure, it stays
        pink = blur(img, 1.0) @ np.array([1, -2, 1], np.float32)          # an ear is pinkish, a wooden post yellowish, a wall grey: the colour gives the shape of the ear, the face model only the place
        q = np.where((skin[ty + 250:ty + 520] > .5).any(0))[0]; m0 = int(np.median(q)) if len(q) else w // 2; full_ = np.zeros((h, w), np.float32); er = np.zeros((h, w), np.float32)
        for sg in (-1, 1): coloured_ear(pink, l, face["ear"], np.clip(skin - face["ear"], 0, 1), m0, sg, ty, full_, er)          # everything between the ear and the cheek belongs to the head (dark sideburn)
        skin = np.clip(np.clip(skin - face["ear"], 0, 1) * g + full_, 0, 1).astype(np.float32); lo_ = cv2.dilate((er > .5).astype(np.uint8), K(41)); skin = np.maximum(skin, cv2.morphologyEx(np.maximum(skin, hair), cv2.MORPH_CLOSE, K(17)) * blur(lo_.astype(np.float32), 4) * (skin + hair > .02)); 
        E2 = {sg: _MEM["pink%d" % sg]["a"] + ty + 230 for sg in (-1, 1) if "pink%d" % sg in _MEM}; dk_ = l[(hair > .9) & (row < 200) & (row > 40)]; dk_ = (float(np.percentile(dk_, 4)) if dk_.size else .1) + .22
        skin0 = skin
        for sg in (-1, 1):
            e_ = E2.get(sg); d_ = E2.get(-sg, ty + 340); e_ = d_ + strip_end(l1, skin0, m0, sg, int(d_), thr) if e_ is None else e_          # hidden ear: down to where the hair really ends
            skin = np.maximum(skin, thin_strip(skin0, hair, l, m0, sg, e_, dk_))
        face = dict(face, face=skin, ear=er)
    sure = False; T_ = {}; c_ = np.where((skin[ty + 250:ty + 520] > .5).any(0))[0]; m_ = int(np.median(c_)) if len(c_) else w // 2
    if key:
        red = ramp(i1[..., 0] - i1[..., 2], .055, .10) * ramp(l1, .18, .28); c_ = np.where((skin[ty + 250:ty + 520] > .5).any(0))[0]; m_ = int(np.median(c_)) if len(c_) else w // 2; skin, e_, _ = whole_ear(skin, face["ear"], red, m_, ty); face = dict(face, face=skin, ear=e_)
        F_ = _MEM.setdefault("sure", []); F_.append(all((red[e_ > .5] > .5).mean() > .7 if (e_ > .5).sum() > 250 else False for e_, red in ((e_[ty + 230:ty + 640, :m_], red[ty + 230:ty + 640, :m_]), (e_[ty + 230:ty + 640, m_:], red[ty + 230:ty + 640, m_:])))); del F_[:-9]; sure = np.mean(F_) > .5
    mid, eL, eR = ear_tops(face["ear"], skin, ty, sure, lambda i, d: d + strip_end(l1, skin if key else skin0, m_, 2 * i - 1, int(ty + d), thr)); et = np.where(np.arange(w) < mid, eL, eR).astype(np.float32)[None]; ear = np.arange(h, dtype=np.float32)[:, None] - et
    only = np.ones((h, w), np.float32); rough = np.zeros((h, w), np.float32); X = np.arange(w)
    if key:                                            # the chair can also show beside the hair just above the ear: going down to the ear, the outline of the hair only goes inwards
        full = ramp(blur(np.clip(hair + skin, 0, 1), 2.6), .46, .74)
        for e, sg, has in ((int(eL), -1, np.mean([f[0] for f in _MEM["has"]]) > .5), (int(eR), 1, np.mean([f[1] for f in _MEM["has"]]) > .5)):
            q0, q1, q2 = max(0, e - 135), min(h - 80, e + 8), min(h - 40, e + 60); side = (X - mid) * sg; out = lambda M: np.where(M.any(1), np.where(M, side[None], -1).max(1), -1).astype(np.float32)
            xo = out(full[q0:q1] > .5); xb = float(np.median(out(skin[e + 6:e + 32] > .5)))
            if (xo < 60).any() or xb < 60: continue
            dark_ = []                                 # is the chair clearly there? dark pixels 6 to 36 px outside the ear / cheek, row by row
            for z, v in enumerate(out(skin[e + 6:e + 125] > .5)):
                c0, c1 = int(mid + sg * (v + 6)), int(np.clip(mid + sg * (v + 36), 0, w - 1)); row_ = l[e + 6 + z, min(c0, c1):max(c0, c1) + 1]
                if v >= 60 and len(row_) > 8: dark_.append((row_ < .42).mean() > .25)
            half = slice(0, mid) if sg < 0 else slice(mid, w); C = _MEM.setdefault("chair%d" % sg, []); C.append(len(dark_) > 30 and float(np.mean(dark_)) > .55); del C[:-9]; chair = np.mean(C) > .5; rough[max(0, e - (60 if chair else 14)):e + 195, half] = 1
            xo = np.array([np.median(xo[max(0, z - 3):z + 4]) for z in range(len(xo))]); xa = float(np.median(xo[:22])); t = ramp(np.arange(q1 - q0, dtype=np.float32), 22, 122); lim_ = np.minimum.accumulate(xo) + 3       # hair runs inwards on its way down; what sticks out again is the chair
            tp = temple(l1, full, skin, mid, e, sg, has, thr, ty)
            M = _MEM.get("line%d" % sg); g_ = (1. if M is None and old is None or tp is not None and len(_MEM["has"]) < 2 else min(1., (M[3] if M else 0) + .34)) if tp is not None else (M[3] - .34 if M else 0)          # comes and goes within three frames
            if g_ > .01:                               # the chair is right behind the hair: the line of the hair counts
                if tp is None: z0, c_, w_ = M[0] + ty, M[1], M[2]
                else:
                    z0, c_, w_ = tp
                    if M is not None: k_ = np.interp(np.arange(z0, z0 + len(c_)) - ty, np.arange(M[0], M[0] + len(M[1])), M[1]); c_ = np.where(np.abs(k_ - c_) < 7, .5 * c_ + .5 * k_, c_).astype(np.float32)
                _MEM["line%d" % sg] = (z0 - ty, c_, w_, g_); w_ = w_ * g_; T_[sg] = (z0, c_, w_); o_ = np.interp(np.arange(q0, q1), np.arange(z0, z0 + len(c_)), c_ + 1.5); v_ = np.interp(np.arange(q0, q1), np.arange(z0, z0 + len(w_)), w_, left=0, right=g_); lim_ = lim_ * (1 - v_) + np.minimum(lim_, o_) * v_; chair = True; rough[max(0, z0 + int(np.argmax(w_ > .5 * g_))):e + 195, half] = 1
            else: _MEM.pop("line%d" % sg, None)
            m_ = lim_[22:]; lim_[22:] = np.convolve(np.pad(m_, 5, "edge"), np.ones(11) / 11, "valid"); below = lim_[-1] if chair or has else 1e4; lim_ = np.concatenate([lim_, np.full(q2 - q1, below)]); lim_[:22] = 1e4; only[q0:q2] *= 1 - ramp(side[None] - lim_[:, None], -1, 3)
        hair = hair * only
    # 1 ears, jaw, neck and collar: the outline of the face model, smoothed, a hair's breadth inside
    x0, b0, sz = face["box"]; inbox = np.zeros((h, w), np.float32); inbox[b0:b0 + sz - 12, x0 + 12:x0 + sz - 12] = 1
    z = l[cloth > .9]; light = len(z) > 500 and np.median(z) > .38; mc = np.maximum(cloth, face["cloth"])
    if light: mc = mc * ramp(blur(l, 1.2), black + .10, black + .20); shirt = np.maximum(face["cloth"], mc)
    else: mc = mc * (1 - inbox) + np.maximum(face["cloth"], cloth * ramp(row, 760, 800)) * inbox; shirt = face["cloth"]
    if key: high = ramp(ear, 150, 195); shirt = shirt * high; mc = mc * (high * inbox + 1 - inbox)          # clothes are never beside the ear: there the black chair looks like a black shirt
    lit = skin > .5; run = np.where(np.arange(w) < mid, np.maximum.accumulate(lit, 1), np.maximum.accumulate(lit[:, ::-1], 1)[:, ::-1]).astype(np.float32)      # 1 = nearer to the nose than the outermost skin pixel of the row
    fm = np.clip(skin + shirt + hair * np.maximum(1 - ramp(ear, 6, 34), run), 0, 1); n, lab, st, _ = cv2.connectedComponentsWithStats((fm > .5).astype(np.uint8))
    if n > 2: fm = fm * (cv2.dilate((lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8), K(5)))
    ei = .13 * blur(cv2.dilate((face["ear"] > .4).astype(np.float32), K(15)), 3); fs = ramp(blur(fm, 2.6), .46 + ei, .74 + ei); s1 = blur(l, 1.0)
    for e, sg in ((int(eL), -1), (int(eR), 1)) if key else ():        # a thin dark line outside the ear is the chair: nothing dark stays outside the last lit pixel of a row
        half = np.zeros((1, w), bool); half[0, slice(0, mid) if sg < 0 else slice(mid, w)] = True; er = (face["ear"] > .5) & half; rr = np.where(er.sum(1) > 3)[0]; rr = rr[(rr > e - 25) & (rr < e + 220)]
        if len(rr) < 60: continue
        r0, r1 = int(rr[0]) + 2, int(rr[-1]) + 1; sk = skin[r0:r1]; side = (X - mid)[None] * sg; zz = s1[r0:r1][er[r0:r1]]
        if r1 - r0 < 40 or len(zz) < 300: continue
        thr = max(black + .15, .66 * float(np.percentile(zz, 75))); f = lambda M: np.where(M.any(1), np.where(M, side, -1).max(1), -1).astype(np.float32); xo, xs = f((s1[r0:r1] > thr) & (sk > .35)), f(sk > .5); ok_ = (xo > 60) & (xs - xo < 30)
        if ok_.sum() < 30: continue
        q_ = np.arange(len(xo)); xo = np.interp(q_, q_[ok_], xo[ok_]); xo = np.array([np.median(xo[max(0, q - 9):q + 10]) for q in q_]); xo = np.convolve(np.pad(xo, 6, "edge"), np.ones(13) / 13, "valid") + 1.5
        gone = np.interp(q_, [0, 10, len(q_) - 12, len(q_) - 1], [0, 1, 1, 0]) * ramp(xs - xo, 1, 4); gone = np.convolve(np.pad(gone, 6, "edge"), np.ones(13) / 13, "valid"); fs[r0:r1] *= 1 - ramp(side - xo[:, None], -1, 1.5) * np.minimum(1, gone * 1.6)[:, None]
    # 2 shirt and hands: matting model inside the shirt / skin area of the person model; the dark chair is not a light shirt
    dist = cv2.distanceTransform((skin < .5).astype(np.uint8), cv2.DIST_L2, 5); near = 1 - ramp(dist, 45, 85); near = near * blur(inbox, 4)
    sh = ramp(guided(l, ramp(mc, .25, .75), 4, 6e-4), .30, .70); hand = ramp(blur(body, 2), .4, .7)
    low = fs * near + np.maximum(rvm * np.maximum(sh, hand), fs * shirt) * (1 - near)
    hd = ((up(prob[..., 2]) > .5) & (rvm > .5) & (cv2.dilate((skin > .5).astype(np.uint8), K(9)) == 0)).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(hd)          # a hand: bare skin that is not face or neck and comes up from the chest
    hd = np.isin(lab, [i for i in range(1, n) if st[i, 4] > 1500 and st[i, 1] + st[i, 3] > max(eL, eR) + 330]).astype(np.float32); HA = rvm * ramp(blur(hd, 3), .2, .5)
    if hd.any(): cl = cv2.morphologyEx(np.maximum(low, HA).astype(np.float32), cv2.MORPH_CLOSE, K(15)); low = np.maximum(np.maximum(low, HA), np.minimum(cl, rvm) * blur(cv2.dilate(hd, K(21)), 4))          # no outline between finger and collar
    low = solid(low, rvm, up(prob[..., 2:5].sum(-1)), ramp(ear, 235, 320), y0 + 1080)
    # 3 hair: strands may stand away from the head at the top, less and less down to the ear
    ph = ((hair + skin) > .5).astype(np.uint8); D = cv2.distanceTransform(1 - ph, cv2.DIST_L2, 5); deep = cv2.distanceTransform(ph, cv2.DIST_L2, 5);          # deep = how far inside
    lim = np.interp(ear, [-190, -110, -50, 0], [48, 14, 4, 1]).astype(np.float32); reach = 1 - ramp(D, lim, lim + np.interp(ear, [-110, -40], [7, 2.5]).astype(np.float32))
    if key:                                            # white wall, dark hair: brightness decides, hair by hair (also inside loose locks)
        zone = blur((D < 40).astype(np.float32), 4) * (1 - blur((deep > 45.5).astype(np.float32), 6)) * (1 - ramp(blur(skin, 3), .15, .5)); far = cv2.erode((a < .02).astype(np.float32), K(9)); m = blur(far, 30)
        wall = np.where(m > .01, blur(l * far, 30) / np.maximum(m, .01), .8); hq = l[(hair > .9) & (row < 200) & (row > 40)]; dark = float(np.percentile(hq, 60)) if hq.size else black + .1; k = ramp((wall - l) / np.maximum(wall - dark, .2), .16, .80)
        top = a * (1 - zone) + np.where(a > .02, k, np.minimum(k, blur((a > .1).astype(np.float32), 8) * 3)) * zone
    else:                                              # colourful wall: smooth outline of the hair, what is bright or strongly coloured at the border is not hair
        s2 = blur(img, .8); sat = s2.max(2) - s2.min(2); ring = (1 - blur((deep > 30.5).astype(np.float32), 6)) * (1 - ramp(blur(skin, 3), .15, .5))
        top = np.minimum(a, 1 - ramp(D, 5, 11)) * (1 - ring * np.maximum(ramp(s2 @ LUM, black + .22, black + .36), np.maximum(ramp(sat, .15, .25), ramp(pink, .075, .105)))); top = ramp(blur(cv2.medianBlur((top * 255).astype(np.uint8), 21).astype(np.float32) / 255, 3.0), .28, .80)
    top = top * only
    top = np.maximum(top * reach, ramp(blur(np.clip(skin + hair * np.maximum(ramp(ear, -62, -30), run * ramp(ear, -110, -90)), 0, 1), 2.6), .46, .74))
    if same is not None and not key: same = ramp(blur(cv2.morphologyEx(same, cv2.MORPH_CLOSE, K(15)), 2.5), .3, .7)          # a poster behind the hair: no teeth from its letters
    if same is not None: top = top * (1 - same * (1 - blur((deep > 20.5).astype(np.float32), 4)))
    t = ramp(ear, -16, 6); a = top * (1 - t) + low * t
    filled = np.zeros((h, w), np.float32); strip = np.zeros((h, w), np.float32)
    for sg, (z0, c_, w_) in T_.items():                 # hair in front of the chair: solid up to the line, nothing outside, no light rim of the chair in it
        z = slice(z0, z0 + len(c_)); side = ((X - mid) * sg)[None]; on = (side > 40).astype(np.float32) * w_[:, None]; sk_ = ramp(blur(skin[z], 1.6), .35, .7); A = np.maximum(ramp(c_[:, None] + .8 - side, -1.3, 1.3), sk_); a[z] = a[z] * (1 - on) + A * on
        strip[z] = np.maximum(strip[z], on * A * (1 - ramp(blur(skin[z], 1.2), .08, .3)) * ramp(l1[z], black + .16, black + .28))
    if rough.any():                                    # where the chair touched the hair: no spikes, dots or notches, one smooth line from the hair to the ear
        rough = cv2.blur(rough, (1, 21)); q = cv2.morphologyEx(cv2.morphologyEx(a.astype(np.float32), cv2.MORPH_CLOSE, K(19)), cv2.MORPH_OPEN, K(15)); q = ramp(blur(q, 3.5), .30, .70)
        q = a * (1 - rough) + q * rough; filled = np.clip(q - a, 0, 1).astype(np.float32); a = q
    if key: strip = np.maximum(strip, (rough > .5) * ramp(l1, thr - .06, thr + .06) * (1 - ramp(deep, 14, 22)) * (ear < 12) * (ear > -110)) * (1 - ramp(i1[..., 0] - i1[..., 2], .03, .08))
    a = np.maximum(a, HA)                              # a finger beside the jaw or the ear stays whole
    if key and light:                                  # black chair between beard and light collar
        k_ = chair_corner(img, a, ty, int(mid))
        if k_ is not None: a = np.minimum(a, k_)
    # 4 loose specks away from the body
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > .25).astype(np.uint8), connectivity=8)
    if n > 2: a = a * cv2.dilate((lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8), K(13))
    # still parts keep the border of the frame before (no shimmer), moving parts do not
    a = a.astype(np.float32); pic = blur(img, 1.5)
    if "a" in _MEM: still = 1 - ramp(np.abs(pic - _MEM["pic"]).max(2), .012, .04); a = a + (_MEM["a"] - a) * .6 * still * (1 - ramp(np.abs(_MEM["a"] - a), .2, .45))
    _MEM.update(small=small, pic=pic, a=a.copy())
    # 5 half-transparent border: colour comes from inside the body, never from the old wall
    a = np.where(a < .05, 0, ramp(a, .05, .97)).astype(np.float32); dot = None
    if key:                                            # a last bit of white wall between the round top of the ear and the hair: never white
        dot = ramp(l1, wall0 - .20, wall0 - .08) * (1 - ramp(i1[..., 0] - i1[..., 2], .05, .10)) * (np.abs(ear) < 60) * (a > .03) * (cv2.distanceTransform((a > .5).astype(np.uint8), cv2.DIST_L2, 3) < 14); dot = blur(cv2.dilate(dot.astype(np.float32), K(5)), .8) if dot.max() > .2 else None
    core = cv2.erode(((a > .985) & (filled < .05) & ((dot is None) | ((0 if dot is None else dot) < .1))).astype(np.float32), K(5)); out, tot = 0, 0
    for s in (3.0, 9.0, 27.0): n_ = blur(core, s); k = (ramp(n_, .01, .06) * (1 - tot))[..., None]; out = out + blur(img * core[..., None], s) / np.maximum(n_, 1e-4)[..., None] * k; tot = tot + k[..., 0]
    out = np.where(tot[..., None] > .02, out / np.maximum(tot, .02)[..., None], img); edge = np.maximum(1 - ramp(blur(cv2.erode(a, K(3)), 1.0), .72, .985), ramp(blur(filled, 1.5), .04, .3)); edge = edge if dot is None else np.maximum(edge, dot)
    rgb = (img + (out - img) * edge[..., None]).clip(0, 1).astype(np.float32)
    if key and not light:                              # black shirt: the narrow strip of cloth between neck and shoulder has no inside of its own, it took the colour of the skin beside it. What is not skin in the recording is cloth there
        z = slice(min(h - 1, ty + 330), min(h, ty + 860)); rb = blur(img[z][..., 0] - img[z][..., 2], 1.0); dk = ((l1[z] < .17) & (rb < .03) & (a[z] > .9) & (cloth[z] > .5)).astype(np.float32); n0 = blur(dk, 14); c_ = np.median(img[z][dk > 0], 0) if dk.sum() > 500 else None
        if c_ is not None:
            o2, t2 = 0, 0
            for s in (3.0, 9.0, 27.0): n_ = blur(dk, s); k = (ramp(n_, .01, .06) * (1 - t2))[..., None]; o2 = o2 + blur(img[z] * dk[..., None], s) / np.maximum(n_, 1e-4)[..., None] * k; t2 = t2 + k[..., 0]
            o2 = o2 + c_ * (1 - t2)[..., None]; k = (edge[z] * (1 - ramp(rb, .02, .06)) * ramp(rgb[z][..., 0] - rgb[z][..., 2], .03, .07) * np.maximum(ramp(n0, .015, .08), ramp(blur(cloth[z], 9), .10, .35) * (1 - ramp(blur(l[z], 5), .24, .38)) * ramp(row[z], 420, 450)))[..., None]; rgb[z] = rgb[z] * (1 - k) + o2 * k
    if key and strip.max() > .1:                       # light spots of the wall or of the chair's rim between hair and ear take the colour of the dark hair beside them (never of the skin)
        z = slice(max(0, ty + 130), min(h, ty + 470)); hd_ = ((l1[z] < black + .17) & (a[z] > .9)).astype(np.float32) * (1 - red[z]); out, tot = 0, 0
        for s in (2.5, 8.0, 24.0): n_ = blur(hd_, s); k = (ramp(n_, .02, .10) * (1 - tot))[..., None]; out = out + blur(img[z] * hd_[..., None], s) / np.maximum(n_, 1e-4)[..., None] * k; tot = tot + k[..., 0]
        k = (blur(strip[z], .8) * ramp(tot, .3, .9))[..., None]; rgb[z] = rgb[z] * (1 - k) + out / np.maximum(tot, .02)[..., None] * k
    return rgb.clip(0, 1).astype(np.float32), a
