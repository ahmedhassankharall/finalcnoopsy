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

def parse(ses, img, ty, cx, size=880):
    """face, ears, hair and cloth probabilities in full-frame size. Model: resnet34.onnx of github.com/yakhyo/face-parsing (release "weights", BiSeNet, 19 CelebAMask classes)"""
    h, w = img.shape[:2]; x0, y0 = int(np.clip(cx - size / 2, 0, w - size)), int(np.clip(ty - 60, 0, h - size)); z = cv2.resize(img[y0:y0 + size, x0:x0 + size], (512, 512), interpolation=cv2.INTER_AREA)
    y = ses.run(["output"], {"input": ((z - np.array([.485, .456, .406], np.float32)) / np.array([.229, .224, .225], np.float32)).transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
    y = np.exp(y - y.max(0)); y /= y.sum(0); o = {}
    for n, k in dict(face=(1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14), ear=(7, 8), hair=(17,), cloth=(16,)).items():
        m = np.zeros((h, w), np.float32); m[y0:y0 + size, x0:x0 + size] = cv2.resize(y[list(k)].sum(0), (size, size), interpolation=cv2.INTER_CUBIC).clip(0, 1); o[n] = m
    o["box"] = (x0, y0, size); return o

_MEM = {}                                              # picture and alpha of the frame before, ear rows of the last frames
def ear_tops(ear, face, ty):
    """(middle column, ear row left, ear row right), steadied over the last frames"""
    c = np.where((face[ty + 250:ty + 520] > .5).any(0))[0]; mid = int(np.median(c)) if len(c) else ear.shape[1] // 2; T = []
    for m in (ear[ty + 230:ty + 640, :mid], ear[ty + 230:ty + 640, mid:]):
        r = np.where((m > .5).sum(1) > 3)[0]; T.append(230 + int(r[0]) if len(r) > 40 else None)
    F = _MEM.setdefault("has", []); F.append([t is not None for t in T]); del F[:-9]
    if None not in T and abs(T[0] - T[1]) > 40: F[-1] = [T[0] <= T[1], T[1] <= T[0]]; T = [min(T)] * 2                 # head turned: one ear is mostly hidden
    k = [t for t in T if t is not None]; d = float(np.mean(k)) if k else 340.; L = _MEM.setdefault("ears", []); L.append([d if t is None else t for t in T]); del L[:-9]
    T = np.median(np.array(L), 0); return mid, ty + float(T[0]), ty + float(T[1])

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

def refine(img, a, prob, y0, ty, face, plate=None, key=True):
    h, w = a.shape; row = (np.arange(h, dtype=np.float32) - ty)[:, None]; l = img @ LUM; rvm = a = a.astype(np.float32).copy()
    small = cv2.resize(img, (w // 4, h // 4), interpolation=cv2.INTER_AREA); old = _MEM.get("small")
    if old is None or old.shape != small.shape or np.abs(old - small).mean() > .035: _MEM.clear()                        # a cut: forget the frame before
    up = lambda p: cv2.copyMakeBorder(cv2.resize(p.astype(np.float32), (1080, 1080), interpolation=cv2.INTER_CUBIC).clip(0, 1), y0, h - 1080 - y0, 0, 0, cv2.BORDER_REPLICATE)
    body, cloth = up(prob[..., 2] + prob[..., 3]), up(prob[..., 4]); hair, skin = face["hair"], face["face"]
    same = None
    if plate is not None:                              # what looks exactly like the empty room is the empty room
        bg, ok = plate; n = ok.shape[0]; d = np.abs(blur(img[:n], 1.2) - blur(bg, 1.2)).max(2); same = np.zeros((h, w), np.float32); q = np.where(ok, 1 - ramp(d, .05, .115), 0).astype(np.float32); same[:n] = cv2.medianBlur((q * 255).astype(np.uint8), 5).astype(np.float32) / 255
    if not key:                                        # colourful room (a wooden post can look like an ear): only where the matting model and the room picture agree
        g = ramp(blur(rvm, 1.0), .30, .75)
        if same is not None: same = same * (1 - ramp(blur(rvm, 2), .80, .95) * ramp(blur(np.clip(skin + hair, 0, 1), 2), .45, .75)); g = g * (1 - ramp(blur(same, 3), .25, .6))      # skin that has the colour of the wood: both models are sure, it stays
        skin = skin * g; face = dict(face, face=skin, ear=face["ear"] * g)
    mid, eL, eR = ear_tops(face["ear"], skin, ty); et = np.where(np.arange(w) < mid, eL, eR).astype(np.float32)[None]; ear = np.arange(h, dtype=np.float32)[:, None] - et
    black = float(np.percentile(l[(hair > .9) & (row < 200) & (row > 40)], 4)) if ((hair > .9) & (row < 200) & (row > 40)).any() else .1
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
            if chair: lim_ = np.minimum(lim_, xa + (min(xb, xa) - xa) * t ** (1.6 if has else 2.6) + (2 + 5 * (1 - t) if has else 10))
            m_ = lim_[22:]; lim_[22:] = np.convolve(np.pad(m_, 5, "edge"), np.ones(11) / 11, "valid"); below = lim_[-1] if chair or has else 1e4; lim_ = np.concatenate([lim_, np.full(q2 - q1, below)]); lim_[:22] = 1e4; only[q0:q2] *= 1 - ramp(side[None] - lim_[:, None], -1, 3)
        hair = hair * only
    # 1 ears, jaw, neck and collar: the outline of the face model, smoothed, a hair's breadth inside
    x0, b0, sz = face["box"]; inbox = np.zeros((h, w), np.float32); inbox[b0:b0 + sz - 12, x0 + 12:x0 + sz - 12] = 1
    z = l[cloth > .9]; light = len(z) > 500 and np.median(z) > .38; mc = np.maximum(cloth, face["cloth"])
    if light: mc = mc * ramp(blur(l, 1.2), black + .10, black + .20); shirt = np.maximum(face["cloth"], mc)
    else: mc = mc * (1 - inbox) + np.maximum(face["cloth"], cloth * ramp(row, 760, 800)) * inbox; shirt = face["cloth"]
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
        wall = np.where(m > .01, blur(l * far, 30) / np.maximum(m, .01), .8); dark = float(np.percentile(l[(hair > .9) & (row < 200) & (row > 40)], 60)); k = ramp((wall - l) / np.maximum(wall - dark, .2), .16, .80)
        top = a * (1 - zone) + np.where(a > .02, k, np.minimum(k, blur((a > .1).astype(np.float32), 8) * 3)) * zone
    else:                                              # colourful wall: smooth outline of the hair, what is bright or strongly coloured at the border is not hair
        s2 = blur(img, .8); sat = s2.max(2) - s2.min(2); ring = (1 - blur((deep > 30.5).astype(np.float32), 6)) * (1 - ramp(blur(skin, 3), .15, .5))
        top = np.minimum(a, 1 - ramp(D, 5, 11)) * (1 - ring * np.maximum(ramp(s2 @ LUM, black + .22, black + .36), ramp(sat, .15, .25))); top = ramp(blur(cv2.medianBlur((top * 255).astype(np.uint8), 9).astype(np.float32) / 255, 2.6), .22, .86)
    top = top * only
    top = np.maximum(top * reach, ramp(blur(np.clip(skin + hair * np.maximum(ramp(ear, -62, -30), run * ramp(ear, -110, -90)), 0, 1), 2.6), .46, .74))
    if same is not None: top = top * (1 - same * (1 - blur((deep > 20.5).astype(np.float32), 4)))
    t = ramp(ear, -16, 6); a = top * (1 - t) + low * t
    filled = np.zeros((h, w), np.float32)
    if rough.any():                                    # where the chair touched the hair: no spikes, dots or notches, one smooth line from the hair to the ear
        rough = cv2.blur(rough, (1, 21)); q = cv2.morphologyEx(cv2.morphologyEx(a.astype(np.float32), cv2.MORPH_CLOSE, K(19)), cv2.MORPH_OPEN, K(15)); q = ramp(blur(q, 3.5), .30, .70)
        q = a * (1 - rough) + q * rough; filled = np.clip(q - a, 0, 1).astype(np.float32); a = q
    a = np.maximum(a, HA)                              # a finger beside the jaw or the ear stays whole
    # 4 loose specks away from the body
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > .25).astype(np.uint8), connectivity=8)
    if n > 2: a = a * cv2.dilate((lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8), K(13))
    # still parts keep the border of the frame before (no shimmer), moving parts do not
    a = a.astype(np.float32); pic = blur(img, 1.5)
    if "a" in _MEM: still = 1 - ramp(np.abs(pic - _MEM["pic"]).max(2), .012, .04); a = a + (_MEM["a"] - a) * .6 * still * (1 - ramp(np.abs(_MEM["a"] - a), .2, .45))
    _MEM.update(small=small, pic=pic, a=a.copy())
    # 5 half-transparent border: colour comes from inside the body, never from the old wall
    a = np.where(a < .05, 0, ramp(a, .05, .97)).astype(np.float32); core = cv2.erode(((a > .985) & (filled < .05)).astype(np.float32), K(5)); out, tot = 0, 0
    for s in (3.0, 9.0, 27.0): n_ = blur(core, s); k = (ramp(n_, .01, .06) * (1 - tot))[..., None]; out = out + blur(img * core[..., None], s) / np.maximum(n_, 1e-4)[..., None] * k; tot = tot + k[..., 0]
    out = np.where(tot[..., None] > .02, out / np.maximum(tot, .02)[..., None], img); edge = np.maximum(1 - ramp(blur(cv2.erode(a, K(3)), 1.0), .72, .985), ramp(blur(filled, 1.5), .04, .3))
    return (img + (out - img) * edge[..., None]).clip(0, 1).astype(np.float32), a
