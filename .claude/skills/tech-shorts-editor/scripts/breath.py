#!/usr/bin/env python3
"""breath.py IN.wav OUT.wav warp.json [picture.png]  : takes every breath, pause and silence out of a finished voice.
Speech is found by its level AND by the voice detector of whisper (a breath is as loud as a soft consonant, the detector tells them apart); hissing sounds (s, sh) at
the edge of a word stay. Between two words KEEP seconds are left, with whatever noise is in them turned down. warp.json = [[new time, old time], ..] : vo.py runs the
pictures along it, so scenes written for the old voice stay in step with the words."""
import json, subprocess, sys
import numpy as np
KEEP, MINCUT, SR = .09, .05, 48000
def load(f, sr): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).copy()
def speech(f):
    from faster_whisper.vad import get_vad_model
    x = load(f, 16000); n = len(x) // 512 * 512; p = np.asarray(get_vad_model()(x[:n])).ravel()                          # one value per 32 ms
    y = load(f, SR); m = len(y) // 480 + 1; z = np.pad(y, 480); P = np.stack([np.abs(np.fft.rfft(z[i * 480:i * 480 + 960] * np.hanning(960))) ** 2 for i in range(m - 1)], 1); F = np.fft.rfftfreq(960, 1 / SR); T = np.arange(m - 1) * .01; db = 10 * np.log10(P[(F > 90)].sum(0) + 1e-9); ref = np.percentile(db, 80); db -= ref   # 10 ms steps
    v = np.interp(T, (np.arange(len(p)) + .5) * .032, p); hf = P[F > 4200].sum(0) / (P[F > 90].sum(0) + 1e-12); vo = 10 * np.log10(P[(F > 90) & (F < 1000)].sum(0) + 1e-9) - ref
    dm = np.median(np.stack([np.roll(db, k) for k in range(-3, 4)]), 0); core = ((v > .5) & (dm > -13)) | (vo > -9)                                                                    # surely a voice
    s = core.copy()
    for step in (1, -1):                                                                                                # from the core outwards: soft ends of a word and s / sh / f, up to 0.14 s
        r = range(len(s)) if step == 1 else range(len(s) - 1, -1, -1); run = 99
        for i in r:
            if core[i]: run = 0; continue
            run += 1; ok = run < 99 and ((run <= 6 and db[i] > -24) or (run <= 11 and hf[i] > .5 and db[i] > -24))
            if ok: s[i] = True
            else: run = 99
    return y, T, s, db, v
def words(a):
    """[start, end] of every piece of speech; everything between them is breath, pause or noise"""
    y, T, s, db, v = speech(a); L = len(y) / SR; R = []; i = 0
    while i < len(s):
        if s[i]:
            j = i
            while j + 1 < len(s) and s[j + 1]: j += 1
            if (v[i:j + 1] > .5).sum() >= 3: R.append([max(0, T[i] - .012), min(L, T[j] + .018)])            # no voice in it = a click, a bump of the microphone
            i = j + 1
        else: i += 1
    M = [R[0]]
    for r in R[1:]:
        if r[0] - M[-1][1] < KEEP + MINCUT: M[-1][1] = r[1]                                                             # closed lips inside a word (p, t, k) are no pause
        else: M.append(r)
    return y, L, M
def main(a, b, w, pic=None):
    y, L, M = words(a)
    o, K, t = [], [[0., 0.]], 0.; n = int(.006 * SR); lead = .04; tail = KEEP - lead
    for k, (p, q) in enumerate(M):
        p1, q1 = max(0, p - lead), min(L, q + (tail if k < len(M) - 1 else .25)); g = y[int(p1 * SR):int(q1 * SR)].copy(); e = np.full(len(g), .12); c0, c1 = int((p - p1) * SR), int((q - p1) * SR); e[c0:c1] = 1; e = np.convolve(np.pad(e, n, mode="edge"), np.hanning(2 * n + 1) / n, "same")[n:-n]; e[:n] *= np.linspace(0, 1, n); e[-n:] *= np.linspace(1, 0, n); o.append(g * e)
        u = min(.3, (q1 - p1) / 2.2); K += [[t + u, p1 + u], [t + q1 - p1 - u, q1 - u]] if k else [[t + q1 - p1 - u, q1 - u]]; t += len(g) / SR
    K.append([t, L]); K = [k for i, k in enumerate(K) if i == 0 or k[0] > K[i - 1][0] + 1e-3]; K[0][1] = max(0., M[0][0] - lead)      # the pictures start with the first word, not with the breath before it
    x = np.concatenate(o); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", b], input=x.astype(np.float32).tobytes(), check=True); json.dump([[round(float(p), 4), round(float(q), 4)] for p, q in K], open(w, "w"))
    C = [(round(M[k][1], 2), round(M[k + 1][0], 2)) for k in range(len(M) - 1)]; print(f"{a}: {L:.1f} -> {t:.1f} s, start -{M[0][0]:.2f} s, {len(C)} places, {sum(q - p for p, q in C):.1f} s:", " ".join(f"{p}-{q}" for p, q in C))
if __name__ == "__main__": main(*sys.argv[1:])
