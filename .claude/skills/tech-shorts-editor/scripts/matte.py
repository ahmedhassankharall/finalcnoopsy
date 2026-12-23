"""Cut the speaker's head out of a talking-head video (for the "head pops out of the frame" look).
  python matte.py head.mp4 model.onnx X0 Y0 W H KEEP_H [workers]
Runs Robust Video Matting on the crop X0,Y0,W,H and writes matte_fg.mp4 (clean foreground colours) and matte_a.mp4 (alpha),
only the top KEEP_H rows. Model: github.com/PeterL1n/RobustVideoMatting release v1.0.0, rvm_mobilenetv3_fp32.onnx
(GPL-3.0; used as an outside tool, not stored in this repo)."""
import subprocess, sys
from multiprocessing import Pool
from pathlib import Path
import numpy as np


def n_frames(v):
    return int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets",
                               "-of", "csv=p=0", v], capture_output=True, text=True).stdout.strip().strip(","))

def job(a):
    v, model, x, y, w, h, keep, f0, f1, k = a
    import onnxruntime as ort
    o = ort.SessionOptions(); o.intra_op_num_threads = 1
    s = ort.InferenceSession(model, o, providers=["CPUExecutionProvider"])
    warm = min(12, f0)                                 # recurrent model: run a few frames first
    rd = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0, (f0 - warm) / 30 - .001):.4f}", "-i", v, "-vf", f"crop={w}:{h}:{x}:{y}",
                           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = lambda p, pf: subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", pf, "-s", f"{w}x{keep}", "-r", "30", "-i", "-",
                                          "-c:v", "libx264", "-crf", "10", "-preset", "veryfast", "-g", "15", "-threads", "1", "-pix_fmt", "yuv444p", p], stdin=subprocess.PIPE)
    A, F = enc(f"mt_a{k}.mp4", "gray"), enc(f"mt_f{k}.mp4", "rgb24")
    r = [np.zeros((1, 1, 1, 1), np.float32)] * 4; ds = np.array([.4], np.float32)
    for i in range(f0 - warm, f1):
        b = rd.stdout.read(w * h * 3)
        if len(b) < w * h * 3: break
        src = (np.frombuffer(b, np.uint8).reshape(h, w, 3).transpose(2, 0, 1)[None] / 255).astype(np.float32)
        fgr, pha, *r = s.run(None, dict(src=src, r1i=r[0], r2i=r[1], r3i=r[2], r4i=r[3], downsample_ratio=ds))
        if i >= f0:
            A.stdin.write((pha[0, 0, :keep] * 255).round().astype(np.uint8).tobytes())
            F.stdin.write((fgr[0, :, :keep].transpose(1, 2, 0) * 255).round().astype(np.uint8).tobytes())
    rd.kill()
    for p in (A, F): p.stdin.close(); assert p.wait() == 0

if __name__ == "__main__":
    v, m = sys.argv[1:3]; x, y, w, h, keep = map(int, sys.argv[3:8]); k = int(sys.argv[8]) if len(sys.argv) > 8 else 4
    n = n_frames(v); b = [n * i // k for i in range(k + 1)]
    with Pool(k) as p: p.map(job, [(v, m, x, y, w, h, keep, b[i], b[i + 1], i) for i in range(k)], chunksize=1)
    for t, o in (("a", "matte_a.mp4"), ("f", "matte_fg.mp4")):
        Path("mt.txt").write_text("".join(f"file 'mt_{t}{i}.mp4'\n" for i in range(k)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", "mt.txt", "-c", "copy", o], check=True)
    print(n, "frames")
