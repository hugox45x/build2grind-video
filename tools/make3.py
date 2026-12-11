import subprocess, os, sys, wave
import numpy as np
from multiprocessing import Pool
from frames3 import *
import glob, importlib
for _f in sorted(glob.glob('frames_*.py')): importlib.import_module(_f[:-3])

SC = [("A", 0, 3), ("B", 3, 8), ("C", 8, 18), ("D", 18, 24), ("E", 24, 30)]

def render(job):
    name, (sc, t0, t1) = job
    fr = VIDEOS[name]["frame"]; d = f"out_{name}"
    tmp, fin = f"{d}/scene_{sc}.tmp.mp4", f"{d}/scene_{sc}.mp4"
    p = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-",
                          "-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",tmp], stdin=subprocess.PIPE)
    for i in range(int((t1 - t0) * 30)):
        p.stdin.write(fr(t0 + i / 30).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.rename(tmp, fin)
    return name, sc

def sfx(name):
    cfg = VIDEOS[name]; SR = 44100; N = 30 * SR; a = np.zeros(N)
    def add(t, s, g=1.0):
        i = int(t * SR); j = min(N, i + len(s))
        if i < N: a[i:j] += s[:j - i] * g
    def tone(f, d, dec, amp=1.0):
        tt = np.arange(int(d * SR)) / SR
        return np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec) * amp
    t = np.arange(N) / SR
    a += 0.05 * np.sin(2 * np.pi * 55 * t) * np.clip(t / 2, 0, 1) * np.where(t < 18, 1, 0.4)
    add(0.0, tone(900, 0.25, 14, 0.5)); add(0.6, tone(1200, 0.3, 12, 0.4))
    prev = None; k = 0
    for i in range(int(3 * 30), int(18 * 30)):
        tm = i / 30; v = cfg["shown"](tm)
        if v is not None and prev is not None and v != prev:
            f = (900 - k * 12) if cfg["down"] else (550 + k * 14)
            add(tm, tone(max(250, f), 0.08, 42, 0.38)); k += 1
        prev = v
    m = int(10 * SR); tt = np.arange(m) / SR
    f = (1200 - 900 * (tt / 10) ** 0.7) if cfg["down"] else (200 + 1000 * (tt / 10) ** 2)
    add(8, np.sin(2 * np.pi * np.cumsum(f) / SR) * (tt / 10) ** 1.5 * 0.16)
    for ms in cfg["milestones"]: add(ms, tone(1568, 0.5, 6, 0.5))
    add(18.0, tone(60, 1.2, 3.5, 0.9)); add(18.5, tone(70, 1.5, 3, 0.9))
    bell = ((659, .5), (880, .35), (1318, .25)) if cfg["down"] else ((1318, .5), (1760, .35), (2637, .25), (3520, .12))
    for f_, g in bell: add(18.5, tone(f_, 2.5, 2.2, g))
    if not cfg["down"]:
        rng = np.random.default_rng(3)
        for q in range(18): add(18.7 + q * 0.09, tone(rng.choice([1568, 2093, 2637, 3136]), 0.2, 18, 0.2))
    add(27.3, tone(1318, 0.5, 8, 0.5)); add(27.3, tone(1760, 0.5, 8, 0.3))
    a = np.tanh(a * 1.2); a = a / np.max(np.abs(a)) * 0.8
    a[-SR // 2:] *= np.linspace(1, 0, SR // 2)
    with wave.open(f"out_{name}/sound.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    names = sys.argv[1:]
    for n in names: os.makedirs(f"out_{n}", exist_ok=True)
    with Pool(2) as pool:
        print(pool.map(render, [(n, s) for n in names for s in SC], chunksize=1))
    for n in names:
        sfx(n); d = f"out_{n}"
        open(f"{d}/list.txt", "w").write("".join(f"file 'scene_{s}.mp4'\n" for s, _, _ in SC))
        subprocess.check_call(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i",f"{d}/list.txt","-c","copy",f"{d}/video_silent.mp4"])
