#!/usr/bin/env python3
"""Cari kandidat muncul/hilang mendadak, gerak patah, frame hitam/beku, dan masalah audio.
Pakai: python3 cek-visual.py video.mp4 [--out cek] [--cuts 90,180]
Butuh ffmpeg dan numpy. Hasilnya KANDIDAT: tetap lihat gambarnya."""
import argparse, json, os, re, subprocess, sys
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("--out", default="cek-visual")
ap.add_argument("--cuts", default="", help="frame potongan adegan yang disengaja")
ap.add_argument("--fps", type=float, help="fps yang diharapkan")
ap.add_argument("--size", help="resolusi yang diharapkan, mis. 1080x1920")
a = ap.parse_args()

info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", a.video],
                                 capture_output=True, check=True, text=True).stdout)["streams"]
vs = next(s for s in info if s["codec_type"] == "video")
au = next((s for s in info if s["codec_type"] == "audio"), None)
num, den = map(int, vs["avg_frame_rate"].split("/"))
fps, size = num / den, f"{vs['width']}x{vs['height']}"
print(f"video: {size}, {fps:.3f} fps, {vs.get('duration', '?')} s; audio: {'ada' if au else 'TIDAK ADA'}")
if a.fps and abs(fps - a.fps) > 0.01:
    print(f"MASALAH: fps {fps:.3f}, seharusnya {a.fps}")
if a.size and size != a.size:
    print(f"MASALAH: resolusi {size}, seharusnya {a.size}")

def log(*args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", a.video, *args, "-f", "null", "-"],
                          capture_output=True, text=True, errors="replace").stderr

for line in log("-vf", "blackdetect=d=0.03:pix_th=0.10", "-an").splitlines():
    m = re.search(r"black_start.*", line)
    if m:
        print("kandidat hitam:", m.group(0))
if au:
    out = log("-vn", "-af", "silencedetect=noise=-45dB:d=0.3,volumedetect")
    for line in out.splitlines():
        m = re.search(r"silence_(start|end):.*", line)
        if m:
            print("kandidat hening:", m.group(0))
    peak = re.search(r"max_volume: (-?[\d.]+) dB", out)
    if peak and float(peak.group(1)) > -0.1:
        print(f"MASALAH: puncak audio {peak.group(1)} dB, kemungkinan pecah (clipping)")
    if au.get("duration") and vs.get("duration") and abs(float(au["duration"]) - float(vs["duration"])) > 0.2:
        print(f"MASALAH: durasi audio {au['duration']} s beda dengan video {vs['duration']} s")
W, H, G = 320, 320, 8
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.video, "-vf", f"scale={W}:{H},format=gray",
                      "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)
if len(f) < 3:
    sys.exit("video terlalu pendek")

def tiles(x, y):
    m = np.abs(x - y) > 25
    return m.reshape(G, H // G, G, W // G).mean(axis=(1, 3))

d = np.stack([np.zeros((G, G))] + [tiles(f[i], f[i - 1]) for i in range(1, len(f))])
cuts = {int(c) for c in a.cuts.split(",") if c}
moved = [int((np.abs(f[i] - f[i - 1]) > 8).sum()) if i else 0 for i in range(len(f))]
start = 1
for t in range(1, len(f) + 1):
    if t < len(f) and moved[t] < 5:
        continue
    if t - start + 1 >= fps / 2:
        print(f"kandidat beku: frame {start - 1}-{t - 1} ({(t - start + 1) / fps:.2f} s)")
    start = t + 1
stutter = [t for t in range(2, len(f) - 1) if moved[t] < 5 and moved[t - 1] > 30 and moved[t + 1] > 30]
if stutter:
    print(f"kandidat gerak putus-putus: {len(stutter)} frame dobel di tengah gerak, mis. {stutter[:10]}")
found = []
for t in range(1, len(f)):
    near = [i for i in range(max(1, t - 3), min(len(f), t + 4)) if i != t]
    spike = (d[t] > 0.08) & (d[t] > 4 * np.median(d[near], axis=0) + 0.02)
    if not spike.any() or any(abs(t - c) <= 1 for c in cuts):
        continue
    if t + 1 < len(f) and tiles(f[t + 1], f[t - 1])[spike].max() < 0.03:
        kind = "kedip 1 frame"
    elif found and found[-1][1] == "kedip 1 frame" and found[-1][0] == t - 1:
        continue
    elif spike.mean() > 0.5:
        kind = "ganti layar penuh (potongan tak terdaftar?)"
    else:
        kind = "muncul/hilang mendadak"
    ys, xs = np.nonzero(spike)
    found.append((t, kind, f"x {xs.min()*100//G}-{(xs.max()+1)*100//G}%, y {ys.min()*100//G}-{(ys.max()+1)*100//G}%"))

os.makedirs(a.out, exist_ok=True)
def sheet(expr, name):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-vf",
                    f"select='{expr}',scale=360:-2,tile=4x3", "-fps_mode", "vfr", f"{a.out}/{name}-%02d.png"], check=True)
sheet(f"not(mod(n\\,{max(1, len(f) // 36)}))", "ringkasan")
if found:
    pick = sorted({n for t, _, _ in found[:16] for n in (t - 1, t, t + 1)})
    sheet("+".join(f"eq(n\\,{n})" for n in pick), "kandidat")
print(f"{len(f)} frame diperiksa, {len(found)} kandidat")
for t, kind, where in found:
    print(f"frame {t}: {kind} ({where})")
print(f"Lihat {a.out}/*.png untuk cek bentuk aneh, terpotong, dan tumpang tindih.")
