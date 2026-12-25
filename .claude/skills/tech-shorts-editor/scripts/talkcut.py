#!/usr/bin/env python3
"""talkcut.py DIR FINISHED.mp4 OUT.mp4 [plan]  : takes breaths and pauses out of a FINISHED talking-head video (short.py) without a new cut-out.
DIR = project folder with voice.wav, segs.json, scenes.py. Whole frames are taken out of picture and voice; where a new scene starts in the pause, the frames before it go, so its
opening movement stays complete. The sound is built again (voice, bed, whooshes at the moved scene starts, same chain as short.py render). `plan` only prints. Writes OUT.json."""
import json, os, subprocess, sys
import numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); import breath
FPS, KEEP, SR = 30, .08, breath.SR
def plan(fin):
    y, L, M = breath.words("voice.wav"); sys.argv = ["short.py"]; import short as Z
    F = Z.Film(); cuts = F.st[1:] if F.sheet else F.st[1:-1]
    q = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", fin, "-vf", "scale=54:96", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, 96, 54).astype(np.int16)
    D = np.abs(np.diff(q, axis=0)).mean((1, 2)); S = [max(range(max(1, round(t * FPS) - 2), min(len(q), round(t * FPS) + 3)), key=lambda k: D[k - 1]) for t in cuts]      # frame on which each scene really starts
    C = []; gaps = [(M[k][1], M[k + 1][0]) for k in range(len(M) - 1)]
    if M[0][0] > .14: gaps.insert(0, (-.05, M[0][0]))
    for p, r in gaps:
        d = int((r - p - KEEP) * FPS + 1e-6)
        if d < 2: continue
        a = max(0, round((p + ((r - p) - d / FPS) / 2) * FPS)); best = None                                      # sound: d frames from a on
        for v in (range(max(1, a - 12), a + 13) if a else [0]):                                                       # picture: d frames from v on
            if v + d >= len(q): continue
            hit = [k for k in S if v < k < v + d]; end = v + d in S; jump = 0 if end else float(np.abs(q[v + d] - q[v - 1]).mean()) if v else 0
            near = min([v + d - k for k in S if 0 <= v + d - k < 12 and not end], default=None)                       # lands in the opening movement of a scene
            c = abs(v - a) * 1.2 + jump * .5 + (60 + 4 * max(v + d - k for k in hit) if hit else 0) + (12 if near is not None and not hit else 0)
            if best is None or c < best[0]: best = (c, v, bool(hit), end, round(jump, 1))
        C.append(dict(a=a, d=d, v=best[1], scene_inside=best[2], at_scene=best[3], jump=best[4], gap=[round(p, 2), round(r, 2)]))
    return y, L, M, F, S, C, len(q)
def main(d, fin, out, only=None):
    fin, out = os.path.abspath(fin), os.path.abspath(out); os.chdir(d); y, L, M, F, S, C, n = plan(fin); lost = sum(c["d"] for c in C)
    new = lambda k: k - sum(min(c["d"], max(0, k - c["v"])) for c in C)                                          # frame of the old video -> frame of the new one
    print(f"{Path(d).name}: {n / FPS:.2f} -> {(n - lost) / FPS:.2f} s, {len(C)} places, {lost / FPS:.2f} s; at a scene change {sum(c['at_scene'] for c in C)}, scene start inside {sum(c['scene_inside'] for c in C)}, picture moved against sound at most {max([abs(c['a'] - c['v']) for c in C], default=0)} frames, biggest jump {max([c['jump'] for c in C], default=0)}")
    if only: return
    e = np.full(len(y), .12)                                                                                          # what is left between the words gets quiet
    for p, r in M:
        u, w = int(max(0, p - .012) * SR), min(len(y), int(r * SR)); e[u:w] = 1; z = min(len(y) - w, int(.05 * SR)); e[w:w + z] = np.maximum(e[w:w + z], np.linspace(1, .12, z) if z > 0 else 0)
    k = int(.006 * SR); e = np.convolve(np.pad(e, k, mode="edge"), np.hanning(2 * k + 1) / k, "same")[k:-k]; y = y * e; parts, at = [], 0
    for c in C:
        parts.append(y[at:c["a"] * SR // FPS].copy()); at = (c["a"] + c["d"]) * SR // FPS
    parts.append(y[at:].copy())
    for g in parts:
        if len(g) > 2 * k: g[:k] *= np.linspace(0, 1, k); g[-k:] *= np.linspace(1, 0, k)
    x = np.concatenate(parts).astype(np.float32); W = Path(out + ".tmp"); W.mkdir(exist_ok=True); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", str(W / "voice.wav")], input=x.tobytes(), check=True)
    total = (n - lost) / FPS; ws = [new(s) / FPS for s in S]; m = len(ws); sel = "+".join(f"between(n,{c['v']},{c['v'] + c['d'] - 1})" for c in C) or "0"
    subprocess.run([sys.executable, str(HERE / "make_music.py"), str(W / "bed.wav"), str(int(total) + 2)], check=True, capture_output=True)
    fc = (f"[0:v]select='not({sel})',setpts=N/{FPS}/TB[vo];[1:a]aresample=48000,afftdn=nr=8:nf=-45,highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=2,apad=whole_dur={total:.2f},aformat=channel_layouts=stereo,asplit=2[v][k];"
          f"[3:a]aresample=48000,volume=-20dB,aformat=channel_layouts=stereo,asplit={m}" + "".join(f"[w{i}]" for i in range(m)) + ";" + "".join(f"[w{i}]adelay={max(0, int(t * 1000) - 30)}:all=1[x{i}];" for i, t in enumerate(ws)) +
          f"[2:a]atrim=0:{total:.2f},volume=-20dB,afade=t=out:st={total - 1:.2f}:d=1[b];[b][k]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350[bd];[v][bd]" + "".join(f"[x{i}]" for i in range(m)) + f"amix=inputs={m + 2}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", fin, "-i", str(W / "voice.wav"), "-i", str(W / "bed.wav"), "-i", str(HERE.parent / "sfx/whoosh.wav"), "-filter_complex", fc, "-map", "[vo]", "-map", "[a]", "-r", str(FPS), "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                    "-threads", os.environ.get("TC_THREADS", "2"), "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", out], check=True)
    json.dump(dict(cuts=C, scenes=[new(s) for s in S], frames=n - lost), open(out + ".json", "w"))
if __name__ == "__main__": main(*sys.argv[1:])
