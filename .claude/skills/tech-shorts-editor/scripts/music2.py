"""music2.py OUT.wav SECONDS MOOD(iphone|android|windows|tips): light background music for voice videos (own synthesis, no copyright): soft beat, bass, keys, plucked melody.
The range of the voice (1-4 kHz) is lowered. Level is set in the mix (vo.py sound): -14 LUFS here."""
import sys, numpy as np, subprocess
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; out, sec, mood = sys.argv[1], float(sys.argv[2]), sys.argv[3]
M = {"iphone": (100, 7, [("A2", "A3 C4 E4 G4"), ("F2", "F3 A3 C4 E4"), ("C3", "G3 C4 E4 B4"), ("G2", "G3 B3 D4 A4")], "E5 G5 A5 C6 B5 G5 E5 D5"),
     "android": (108, 11, [("D2", "D3 F3 A3 C4"), ("A#2", "A#3 D4 F4 A4"), ("F2", "F3 A3 C4 G4"), ("C3", "C4 E4 G4 A#4")], "A5 F5 G5 D5 F5 C5 D5 A4"),
     "windows": (96, 23, [("E2", "E3 G3 B3 D4"), ("C3", "C4 E4 G4 B4"), ("G2", "G3 B3 D4 F#4"), ("D3", "D4 F#4 A4 E5")], "B4 D5 E5 G5 F#5 D5 B4 A4"),
     "tips": (112, 31, [("C3", "C4 E4 G4 B4"), ("A2", "A3 C4 E4 G4"), ("F2", "F3 A3 C4 E4"), ("G2", "G3 B3 D4 E4")], "G5 E5 C5 D5 E5 G5 A5 E5")}
bpm, seed, CH, MEL = M[mood]; R = np.random.default_rng(seed); beat = 60 / bpm; n = int((sec + 4) * SR); L = np.zeros((n, 2)); D = np.zeros((n, 2)); W = np.zeros((n, 2)); MEL = MEL.split()
N = {k: i for i, k in enumerate("C C# D D# E F F# G G# A A# B".split())}
def hz(s): return 440 * 2 ** ((N[s[:-1]] + 12 * (int(s[-1]) + 1) - 69) / 12)
def f_(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, "hp", fs=SR, output="sos"), x, axis=0)
    if hi: x = sosfilt(butter(o, hi, "lp", fs=SR, output="sos"), x, axis=0)
    return x
def add(b, x, t, g=1., pan=0.):
    i = int(t * SR)
    if i < 0 or i >= n: return
    x = x[:n - i]; b[i:i + len(x), 0] += x * g * np.cos((pan + 1) * np.pi / 4) * 1.2; b[i:i + len(x), 1] += x * g * np.sin((pan + 1) * np.pi / 4) * 1.2
def env(d, a=.004, k=5.): t = np.arange(int(d * SR)) / SR; return np.minimum(1, t / a) * np.exp(-k * t / d) * np.minimum(1, (d - t) / .02)
def key(f, d):      # electric piano: sine with a little bell, slightly detuned
    t = np.arange(int(d * SR)) / SR; e = env(d, .006, 3.2); return sum(np.sin(2 * np.pi * f * c * t + 1.1 * np.exp(-6 * t) * np.sin(2 * np.pi * f * c * 2 * t)) for c in (.9985, 1.0015)) * e * .5
def pluck(f, d=.5): t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) * np.exp(-9 * t) + .12 * np.sin(6 * np.pi * f * t) * np.exp(-16 * t)) * env(d, .003, 6)
def pad(f, d): t = np.arange(int(d * SR)) / SR; return sum(np.sin(2 * np.pi * f * c * t + p) + .3 * np.sin(4 * np.pi * f * c * t + p) for c, p in ((.996, 0), (1, 1.3), (1.004, 2.6))) / 3 * np.minimum(1, np.minimum(t / .5, (d - t) / .5))
def bass(f, d): t = np.arange(int(d * SR)) / SR; return np.tanh(1.7 * (np.sin(2 * np.pi * f * t) + .28 * np.sin(4 * np.pi * f * t))) * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .05) * np.exp(-1.2 * t / d)
t = np.arange(int(.32 * SR)) / SR; kick = np.sin(2 * np.pi * (48 * t + 62 * (1 - np.exp(-28 * t)) / 28)) * np.exp(-11 * t) * np.minimum(1, t / .002)
t = np.arange(int(.2 * SR)) / SR; snap = f_(R.standard_normal(len(t)), 900, 5200) * (np.exp(-34 * t) + .5 * np.exp(-60 * np.abs(t - .012))) * .5 + .22 * np.sin(2 * np.pi * 210 * t) * np.exp(-30 * t)
def hat(d): t = np.arange(int(d * 5 * SR)) / SR; return f_(R.standard_normal(len(t)), 6500, 13000) * np.exp(-t / d) * np.minimum(1, t / .002)
bar = 4 * beat; sw = .06 * beat; B = int(np.ceil((sec + 2) / bar)); pat = [0, 3, 6, 10, 12]; mel = [(0, 0), (1.5, 1), (2.5, 2), (4, 3), (5.5, 4), (7, 5)]
for b in range(B):
    T = b * bar; root, ch = CH[b % 4]; ch = ch.split(); quiet = b % 16 in (14, 15) and b > 4       # two bars without drums now and then
    for c in ch: add(W, f_(pad(hz(c), bar + .5), 180, 1700), T - .2 if b else T, .055, R.uniform(-.6, .6))
    for j, s in enumerate((0, 1.5, 2.5) if b % 2 == 0 else (0, 1.5, 3)):
        for i, c in enumerate(ch): add(D, key(hz(c), 1.1 * beat if j else 1.7 * beat), T + s * beat + i * .006, .10 * R.uniform(.85, 1.05), -.35 + .22 * i)
    f = hz(root); f = f if f < 90 else f / 2
    for s, d in ((0, 1.3), (1.5, .8), (2.5, .5), (3, .9)): add(L, bass(f * (2 if s == 2.5 else 1), d * beat), T + s * beat, .30)
    if not quiet:
        for s in (0, 2) if b % 2 == 0 else (0, 1.75, 2.5): add(L, kick, T + s * beat, .55)
        for s in (1, 3): add(D, snap, T + s * beat, .17)
        for s in range(8): add(D, hat(.03 if s % 2 else .018), T + s * beat / 2 + (sw if s % 2 else 0), .075 if s % 2 else .04, .3)
    if b % 4 in (0, 1) or b % 8 == 6:
        o = (b // 4) % 2
        for p, m in mel[:6 if b % 2 == 0 else 4]: add(W, pluck(hz(MEL[(m + 3 * o + b) % len(MEL)])), T + p * beat / 2, .085 * R.uniform(.8, 1), R.uniform(-.5, .5))
def echo(x):
    y = x.copy(); d = int(.75 * beat * SR)
    for i in range(1, 4): z = np.roll(x, i * d, 0) * .42 ** i; z[:i * d] = 0; y += z[:, ::-1] if i % 2 else z
    return y
W = echo(W); t = np.arange(int(1.4 * SR)) / SR; ir = f_(R.standard_normal((len(t), 2)) * np.exp(-t / .3)[:, None], 300, 4500); ir /= np.sqrt((ir ** 2).sum(0)); wet = np.stack([fftconvolve(W[:, c] + .35 * D[:, c], ir[:, c])[:n] for c in (0, 1)], 1)
L *= .36; D *= 1.5; W *= 2.3; wet *= 2; y = L + D + W + .22 * wet; k = np.arange(n) / SR; ph = (k / beat) % 1; y -= (D + W) * (.18 * np.exp(-ph * 5))[:, None]      # breathes with the beat
y = y[:int(sec * SR)]; i = np.minimum(1, np.arange(len(y)) / (.25 * SR)); y *= i[:, None]
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "highpass=f=45,equalizer=f=2400:t=q:w=0.9:g=-2,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,alimiter=limit=0.8:level=disabled", "-ar", str(SR), "-c:a", "pcm_s16le", out], input=(y / np.abs(y).max() * .8).astype(np.float32).tobytes(), check=True)
