#!/usr/bin/env python3
"""Takes black chair out of the corner between beard and LIGHT collar in a finished cut-out (edges.chair_corner; `matte` does it by itself since 25 December 2026).
python3 corner_fix.py DIR            all frames, matte_a.mp4 and matte_fg.mp4 are replaced (the old ones go to DIR/cut_corner_before)
python3 corner_fix.py DIR OUT.jpg t1 t2 ..   only pictures: recorded | before | after"""
import json, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import edges as E
d = sys.argv[1]; need = json.load(open(d + "/matte_need.json")); p = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height,r_frame_rate", "-of", "json", d + "/matte_fg.mp4"], capture_output=True, text=True).stdout)["streams"][0]; W, H = p["width"], p["height"]; FPS = eval(p["r_frame_rate"])
def rd(f, pix, k0=0): return subprocess.Popen(["ffmpeg", "-v", "error"] + (["-ss", f"{(k0 - .5) / FPS:.4f}"] if k0 else []) + ["-i", f, "-vf", f"scale={W}:{H}:flags=lanczos", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", pix, "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
def cut(img):
    """a hard cut: forget the frame before"""
    q = cv2.resize(img, (W // 8, H // 8), interpolation=cv2.INTER_AREA); o = E._MEM.get("tiny")
    if o is not None and np.abs(o - q).mean() > .035: E._MEM.clear()
    E._MEM["tiny"] = q
def one(img, a, fg):
    """img, fg 0..1 rgb, a 0..1 -> (a, fg, removed pixels) or None"""
    cut(img); r = np.where((a > .5).sum(1) > 60)[0]
    if len(r) < 600: return None
    ty = int(r[0]); mid = int(np.median(np.where(a[ty + 200:ty + 400] > .5)[1])); z = slice(min(H - 40, ty + 800), min(H, ty + 1000)); s = (img[z] @ E.LUM)[a[z] > .95]
    if len(s) < 500 or np.median(s) < .38: return None          # dark shirt: the chair does not show there
    k = E.chair_corner(img, a, ty, mid)
    if k is None: return None
    b = np.minimum(a, k); ch = (a - b) > .02; ys, xs = np.where(ch)
    if not len(ys): return None
    z, x = slice(max(0, ys.min() - 40), ys.max() + 40), slice(max(0, xs.min() - 40), xs.max() + 40); core = cv2.erode((b[z, x] > .985).astype(np.float32), E.K(5)); out, tot = 0, 0          # the new border takes its colour from inside the body
    for q in (3.0, 9.0): n = E.blur(core, q); t = (E.ramp(n, .01, .06) * (1 - tot))[..., None]; out = out + E.blur(fg[z, x] * core[..., None], q) / np.maximum(n, 1e-4)[..., None] * t; tot = tot + t[..., 0]
    out = np.where(tot[..., None] > .02, out / np.maximum(tot, .02)[..., None], fg[z, x]); w = ((1 - E.ramp(E.blur(cv2.erode(b[z, x], E.K(3)), 1.0), .72, .985)) * E.ramp(E.blur(cv2.dilate(ch[z, x].astype(np.uint8), E.K(9)).astype(np.float32), 2), .2, .6))[..., None]
    f = fg.copy(); f[z, x] = fg[z, x] + (out - fg[z, x]) * w; return b, f.clip(0, 1), int(((a > .5) & (b <= .5)).sum())
F8 = lambda b, c: np.frombuffer(b, np.uint8).reshape((H, W, c) if c > 1 else (H, W)).astype(np.float32) / 255
def part(x):
    k, k0, k1 = x; k_ = max(0, k0 - 4); P = [rd(f"{d}/{f}", c, k_) for f, c in (("head.mp4", "rgb24"), ("matte_a.mp4", "gray"), ("matte_fg.mp4", "rgb24"))]; log = []; E._MEM.clear()
    enc = lambda f, pix: subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", pix, "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-crf", "9", "-preset", "veryfast", "-g", "15", "-threads", "1", "-pix_fmt", "yuv444p", f], stdin=subprocess.PIPE)
    A, G = enc(f"{d}/cf_a{k:02d}.mp4", "gray"), enc(f"{d}/cf_f{k:02d}.mp4", "rgb24")
    for i in range(k_, k1):
        h, a, f = P[0].stdout.read(W * H * 3), P[1].stdout.read(W * H), P[2].stdout.read(W * H * 3); r = one(F8(h, 3), F8(a, 1), F8(f, 3)) if need[i] else None
        if r is not None: a, f = (r[0] * 255 + .5).astype(np.uint8).tobytes(), (r[1] * 255 + .5).astype(np.uint8).tobytes(); log.append((i, r[2])) if i >= k0 else None
        if i >= k0: A.stdin.write(a); G.stdin.write(f)
    for q in (A, G): q.stdin.close(); q.wait()
    for q in P: q.kill()
    return log
if __name__ == "__main__":
    if len(sys.argv) > 3:
        from PIL import Image
        R = []
        for t in map(float, sys.argv[3:]):
            h, a, f = [q.stdout.read(W * H * c) for q, c in zip([rd(f"{d}/{g}", c, round(t * 30)) for g, c in (("head.mp4", "rgb24"), ("matte_a.mp4", "gray"), ("matte_fg.mp4", "rgb24"))], (3, 1, 3))]; h, a, f = F8(h, 3), F8(a, 1), F8(f, 3); E._MEM.clear(); r = one(h, a, f); b, g = (a, f) if r is None else r[:2]; ty = int(np.where((a > .5).sum(1) > 60)[0][0]); mid = int(np.median(np.where(a[ty + 200:ty + 400] > .5)[1])); q = a[ty + 380:min(H - 2, ty + 800), mid:] <= .5; e = np.where(q.any(1), q.argmax(1), 999); y, x = ty + 380 + int(e.argmin()), mid + int(e.min()); wall = np.array([.24, .30, .20], np.float32); v = [h, f * a[..., None] + wall * (1 - a[..., None]), g * b[..., None] + wall * (1 - b[..., None])]
            o = Image.new("RGB", (3 * 424, 424), "white"); [o.paste(Image.fromarray((i.clip(0, 1) * 255).astype(np.uint8)).crop((x - 90, y - 100, x + 60, y + 50)).resize((420, 420), Image.LANCZOS), (j * 424, 0)) for j, i in enumerate(v)]; R.append(o); print(t, "removed", 0 if r is None else r[2], flush=True)
        O = Image.new("RGB", (2 * 1280, -(-len(R) // 2) * 424), "red"); [O.paste(r, (i % 2 * 1280, i // 2 * 424)) for i, r in enumerate(R)]; O.save(sys.argv[2], quality=92)
    else:
        n = len(need); c = int(os.environ.get("PARTS", 3)); b = [n * i // c for i in range(c + 1)]
        with ProcessPoolExecutor(c) as q: L = sum(q.map(part, [(i, b[i], b[i + 1]) for i in range(c)]), [])
        os.makedirs(d + "/cut_corner_before", exist_ok=True); G = []
        for t, o in (("a", "matte_a.mp4"), ("f", "matte_fg.mp4")):
            open(d + "/cf.txt", "w").write("".join(f"file 'cf_{t}{i:02d}.mp4'\n" for i in range(c))); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", d + "/cf.txt", "-c", "copy", f"{d}/cf_{o}"], check=True)
            m = [int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip().strip(",")) for f in (f"{d}/{o}", f"{d}/cf_{o}")]; assert m[0] == m[1], m
            os.replace(f"{d}/{o}", f"{d}/cut_corner_before/{o}"); os.replace(f"{d}/cf_{o}", f"{d}/{o}"); [os.remove(f"{d}/cf_{t}{i:02d}.mp4") for i in range(c)]
        os.remove(d + "/cf.txt")
        for i, v in L: (G[-1].append((i, v)) if G and i - G[-1][-1][0] < 12 else G.append([(i, v)])) if v > 5 else None
        print(f"{d.rstrip('/').split('/')[-1]}: chair taken out of the collar corner in {sum(v > 5 for _, v in L)} frames, {len(G)} places"); [print(f"   {g[0][0] / 30:6.2f} - {g[-1][0] / 30:6.2f} s  up to {max(v for _, v in g)} px") for g in G]
