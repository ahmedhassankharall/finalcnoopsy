"""Clean cut-out edges of the speaker: no chair, no bits of the old room, no light rim of the old wall around the hair.
refine(img, a, prob, y0, ty, plate) -> (rgb, alpha); img = recorded frame 0..1 (not graded), a = alpha of the matting model,
prob = class probabilities of the person model (256 px, crop 1080 x 1080 from row y0), ty = top of the head, plate = (empty room, known) or None."""
import cv2
import numpy as np
cv2.setNumThreads(1)
ramp = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1)
def blur(x, s):
    if s < 6: return cv2.GaussianBlur(x, (0, 0), s)
    h, w = x.shape[:2]; return cv2.resize(cv2.GaussianBlur(cv2.resize(x, (w // 4, h // 4), interpolation=cv2.INTER_AREA), (0, 0), s / 4), (w, h), interpolation=cv2.INTER_LINEAR)

def guided(I, p, r, eps):
    """edge-aware smoothing: moves the border of p to the real border in I"""
    box = lambda x: cv2.blur(x, (2 * r + 1, 2 * r + 1)); mi, mp = box(I), box(p); a = (box(I * p) - mi * mp) / (box(I * I) - mi * mi + eps); b = mp - a * mi
    return np.clip(box(a) * I + box(b), 0, 1)

_MEM = {}                                              # picture, alpha and chair of the frame before
_LAST = []                                             # ear rows of the last frames
def ear_tops(skin, ty):
    """(middle column, ear row left, ear row right): up from the widest part of the ears until the face gets narrow; steadied over the last frames"""
    h, w = skin.shape; r0, r1 = ty + 262, min(h, ty + 560); m = skin[r0:r1] > .5; mid = int(np.median(np.where(m.any(0))[0])) if m.any() else w // 2; T, J = [], []
    for side in (m[:, :mid][:, ::-1], m[:, mid:]):
        x = np.where(side.any(1), side.shape[1] - 1 - np.argmax(side[:, ::-1], 1), 0).astype(np.float32); x = np.convolve(np.pad(x, 4, "edge"), np.ones(9) / 9, "valid"); k = 60 + int(np.argmax(x[60:210]))
        lo = np.where(x[:k] < x[k] - 10)[0]; T.append(262 + (int(lo[-1]) if len(lo) else 0)); J.append(len(lo) > 0 and T[-1] > 285)
    d = float(np.mean([t for t, j in zip(T, J) if j])) if any(J) else 340.; T = [t if j else d for t, j in zip(T, J)]
    if abs(T[0] - T[1]) > 60: T = [d, d]
    _LAST.append(T); del _LAST[:-9]; T = np.median(np.array(_LAST), 0); return mid, ty + float(T[0]), ty + float(T[1])

def refine(img, a, prob, y0, ty, plate=None, key=True):
    h, w = a.shape; row = (np.arange(h, dtype=np.float32) - ty)[:, None]; l = img @ np.array([.299, .587, .114], np.float32); a = a.copy()
    small = cv2.resize(img, (w // 4, h // 4), interpolation=cv2.INTER_AREA); old = _MEM.get("small")
    if old is None or old.shape != small.shape or np.abs(old - small).mean() > .035: _MEM.clear(); _LAST.clear()         # a cut: forget the frame before
    up = lambda p: cv2.copyMakeBorder(cv2.resize(p.astype(np.float32), (1080, 1080), interpolation=cv2.INTER_CUBIC).clip(0, 1), y0, h - 1080 - y0, 0, 0, cv2.BORDER_REPLICATE)
    hair, skin, cloth = up(prob[..., 1]), up(prob[..., 2] + prob[..., 3]), up(prob[..., 4]); K = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    # 1 the chair is blue-black and darker than the hair; colour decides beside the ears, the class map below them
    mid, eL, eR = ear_tops(skin, ty); et = np.where(np.arange(w) < mid, eL, eR).astype(np.float32)[None]; black = float(np.percentile(l[(hair > .9) & (row < 200) & (row > 40)], 4)); ear = np.arange(h, dtype=np.float32)[:, None] - et      # rows below the top of the ear of that side
    soft = blur(img, 2.5); br = soft[..., 2] - soft[..., 0]; sl = blur(l, 2.0); s1 = blur(l, 1.0); body = (skin > .5).astype(np.uint8); rim = 1 - cv2.erode(body, K(61)); thin = 1 - cv2.erode(body, K(45))
    was = cv2.dilate(_MEM["chair"], K(5)) > 0 if "chair" in _MEM else np.zeros((h, w), bool)
    c = (((br > .026) & (sl < black + .085) | was & (br > .010) & (sl < black + .13)) & (ear > -110) & (ear < 300) & (cloth < .5) & (rim > 0)).astype(np.uint8); c = cv2.morphologyEx(c, cv2.MORPH_OPEN, K(7)); n, lab, st, _ = cv2.connectedComponentsWithStats(c)
    for i in range(1, n):
        if st[i, 4] < (70 if (was & (lab == i)).any() else 350) or st[i, 1] + st[i, 3] < et[0, st[i, 0] + st[i, 2] // 2] - 25: c[lab == i] = 0        # a small spot or one that ends above the ear is hair
    weak = (((s1 < black + .10) & (br > -.012) | (s1 < black + .035) | was & (s1 < black + .12)) & (ear > 4) & (ear < 215) & (cloth < .6) & (thin > 0)).astype(np.uint8); n, lab = cv2.connectedComponents(weak | (c & (ear > 4))); hit = np.zeros(n, bool)
    hit[np.unique(lab[(c > 0) & (lab > 0)])] = True; hit[np.unique(lab[(skin < .5) & (weak > 0)])] = True; hit[0] = False; c = c | hit[lab].astype(np.uint8)
    _MEM["chair"] = c.copy(); chair = guided(l, cv2.dilate(c, K(9)).astype(np.float32), 4, 4e-4); chair = ramp(chair, .35, .7)
    keep = np.clip(skin + cloth + hair * (1 - ramp(ear, 0, 40)), 0, 1); keep = guided(l, ramp(keep, .25, .75), 5, 6e-4); keep = ramp(keep, .30, .70)
    a *= np.minimum(1 - ramp(ear, -70, -10) * (1 - keep), 1 - chair)
    # 2 white wall, dark hair: brightness decides around the hair, hair by hair (also inside loose locks)
    if key:
        near = cv2.dilate(((hair > .5) & (ear < 0)).astype(np.uint8), K(41)); inner = cv2.erode(((hair + skin) > .5).astype(np.uint8), K(91)); zone = blur(near.astype(np.float32), 4) * (1 - blur(inner.astype(np.float32), 6)) * (1 - ramp(blur(skin, 3), .15, .5)) * (1 - ramp(ear, -45, 0))
        far = cv2.erode((a < .02).astype(np.float32), K(9)); m = blur(far, 30); wall = np.where(m > .01, blur(l * far, 30) / np.maximum(m, .01), .8); dark = float(np.percentile(l[(hair > .9) & (row < 200) & (row > 40)], 60))
        k = ramp((wall - l) / np.maximum(wall - dark, .2), .16, .80); a = a * (1 - zone) + np.where(a > .02, k, np.minimum(k, blur((a > .1).astype(np.float32), 8) * 3)) * zone
    # where the chair touches the hair above the ear, the hair runs straight down to the ear
    for e, sg in ((int(eL), -1), (int(eR), 1)):
        half = (slice(None), slice(0, mid)) if sg < 0 else (slice(None), slice(mid, w)); X = np.arange(w, dtype=np.float32)
        if c[max(0, e - 110):e + 60][half].sum() < 350 or e + 40 >= h: continue
        out = lambda M: float(np.median([(mid - np.argmax(q[:mid])) if sg < 0 else (w - 1 - np.argmax(q[::-1]) - mid) for q in M]))
        xa, xb = out(a[e - 84:e - 68] > .5), out(skin[e + 12:e + 36] > .5); t = ramp(np.arange(h, dtype=np.float32), e - 76, e - 4)[:, None]; lim = xa + (min(xa, xb) - xa) * t
        cut = ramp((X[None] - mid) * sg - lim, 0, 4); top = np.arange(h)[:, None]; a = a * np.where((top > e - 76) & (top < e + 12), 1 - cut, 1)
    # 3 what looks exactly like the empty room is the empty room
    if plate is not None:
        bg, ok = plate; n = ok.shape[0]; d = np.abs(blur(img[:n], 1.2) - blur(bg, 1.2)).max(2); same = np.where(ok, 1 - ramp(d, .05, .115), 0).astype(np.float32); same = cv2.medianBlur((same * 255).astype(np.uint8), 5).astype(np.float32) / 255
        inside = blur(cv2.erode(((hair[:n] + skin[:n] + cloth[:n]) > .5).astype(np.uint8), K(41)).astype(np.float32), 4); a[:n] *= 1 - same * (1 - inside)
    # 4 pinholes in the skin and shirt border, then loose specks away from the body
    a = np.where(ear > 0, cv2.morphologyEx(a.astype(np.float32), cv2.MORPH_CLOSE, K(7)), a).astype(np.float32)
    n, lab, st, _ = cv2.connectedComponentsWithStats((a > .25).astype(np.uint8), connectivity=8)
    if n > 2: a *= cv2.dilate((lab == 1 + int(np.argmax(st[1:, 4]))).astype(np.uint8), K(13))
    # still parts keep the border of the frame before (no shimmer), moving parts do not
    pic = blur(img, 1.5)
    if "a" in _MEM: still = 1 - ramp(np.abs(pic - _MEM["pic"]).max(2), .012, .04); a = a + (_MEM["a"] - a) * .6 * still
    _MEM.update(small=small, pic=pic, a=a.copy())
    # 5 half-transparent border: colour comes from inside the body, never from the old wall
    a = np.where(a < .05, 0, ramp(a, .05, .97)).astype(np.float32); core = cv2.erode((a > .985).astype(np.float32), K(5)); out, tot = 0, 0
    for s in (3.0, 9.0, 27.0): n_ = blur(core, s); k = (ramp(n_, .01, .06) * (1 - tot))[..., None]; out = out + blur(img * core[..., None], s) / np.maximum(n_, 1e-4)[..., None] * k; tot = tot + k[..., 0]
    out = np.where(tot[..., None] > .02, out / np.maximum(tot, .02)[..., None], img); edge = 1 - ramp(blur(cv2.erode(a, K(3)), 1.0), .72, .985)
    return (img + (out - img) * edge[..., None]).clip(0, 1).astype(np.float32), a
