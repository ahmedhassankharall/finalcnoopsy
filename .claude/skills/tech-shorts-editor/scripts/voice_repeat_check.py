#!/usr/bin/env python3
"""Finds the same word or phrase spoken twice in a row by comparing the SOUND (a transcript often hides repeated words).
python3 voice_repeat_check.py FILE.wav [FILE ..]   lists the most similar neighbouring pieces: time of the first, distance to the second, length, similarity 0..1. Listen to / read everything above about .80"""
import sys, subprocess, numpy as np
def mel(n=40, sr=16000, nfft=512, lo=90, hi=7000):
    m = lambda f: 2595 * np.log10(1 + f / 700); e = 700 * (10 ** (np.linspace(m(lo), m(hi), n + 2) / 2595) - 1); b = np.fft.rfftfreq(nfft, 1 / sr); return np.array([np.clip(np.minimum((b - e[i]) / (e[i + 1] - e[i]), (e[i + 2] - b) / (e[i + 2] - e[i + 1])), 0, None) for i in range(n)])
M = mel()
def feat(f):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16).astype(np.float32) / 32768; x = np.append(x[0], x[1:] - .95 * x[:-1]); n = (len(x) - 400) // 160; w = np.lib.stride_tricks.sliding_window_view(x, 400)[::160][:n] * np.hanning(400); p = np.abs(np.fft.rfft(w, 512)) ** 2; e = 10 * np.log10(p.sum(1) + 1e-9); q = np.log(p @ M.T + 1e-7)
    on = e > np.percentile(e, 95) - 32; q -= q[on].mean(0); q = q / q[on].std(0); q -= q.mean(1, keepdims=True); q = np.concatenate([q, np.gradient(np.convolve(np.ones(1), np.ones(1))[0] * q, axis=0) * 1.5], 1); return q / (np.linalg.norm(q, axis=1, keepdims=True) + 1e-6), on
def run(f):
    q, on = feat(f); T = len(q); H = []; lags = np.arange(14, 420); D = np.full((len(lags), T), -1., np.float32)
    for i, L in enumerate(lags): D[i, :T - L] = (q[:T - L] * q[L:]).sum(1) * (on[:T - L] & on[L:])
    D2 = D.copy()                                      # the second time a little faster or slower: neighbouring lags count too
    for s in (1, 2): D2[s:] = np.maximum(D2[s:], D[:-s]); D2[:-s] = np.maximum(D2[:-s], D[s:])
    for W in (22, 34, 55, 90):
        c = np.cumsum(np.pad(D2, ((0, 0), (1, 0))), 1); m = (c[:, W:] - c[:, :-W]) / W
        for i, L in enumerate(lags):
            if L < W * .92 or L > W * 1.1 + 75 + W: continue          # the second time starts right after the first (pause up to 0.75 s)
            t = int(m[i].argmax())
            for t in np.where(m[i] > (.66 if W < 30 else .60 if W < 50 else .55))[0][::3]: H.append((float(m[i, t]) + .0012 * W, t / 100, L / 100, W / 100))
    H.sort(reverse=True); o = []
    for s, t, L, W in H:
        if all(abs(t - u) > .35 for _, u, _, _ in o): o.append((s, t, L, W))
        if len(o) == 7: break
    return o
if __name__ == "__main__":
    for f in sys.argv[1:]: print(f.split("/")[-2] if f.endswith("voice.wav") else f.split("/")[-1], " ".join(f"{t:.2f}s+{L:.2f}({W:.2f}s):{s:.2f}" for s, t, L, W in run(f)), flush=True)
