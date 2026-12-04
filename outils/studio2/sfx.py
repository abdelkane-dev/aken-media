"""Bruitages synthétiques (numpy, aucun échantillon tiers) et mixage avec la musique."""
import numpy as np, wave, subprocess
R = 44100

def env(n, a=0.004, d=0.9):
    t = np.arange(n) / R
    return np.minimum(t / a, 1) * np.exp(-t / (d * n / R / 5))

def pop(f0=700, f1=1300, dur=0.11):
    n = int(R * dur); t = np.arange(n) / R
    f = f0 + (f1 - f0) * (t / dur)
    return np.sin(2 * np.pi * np.cumsum(f) / R) * env(n, 0.003, 1) * 0.6

def tick(dur=0.03):
    n = int(R * dur); rng = np.random.default_rng(3)
    return rng.standard_normal(n) * env(n, 0.001, 1) * 0.12

def whoosh(dur=0.45, up=True):
    n = int(R * dur); rng = np.random.default_rng(5); x = rng.standard_normal(n)
    k = np.linspace(0, 1, n); k = k if up else k[::-1]
    sm = np.cumsum(x); y = x - np.convolve(x, np.ones(40) / 40, 'same') * (1 - k) ** 2
    return y * np.sin(np.pi * np.linspace(0, 1, n)) ** 1.5 * 0.22

def hit(dur=0.28):
    n = int(R * dur); t = np.arange(n) / R; rng = np.random.default_rng(9)
    f = 150 * np.exp(-t * 14) + 50
    return (np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-t * 11) * 0.9 + rng.standard_normal(n) * np.exp(-t * 60) * 0.25)

def ding(dur=0.7):
    n = int(R * dur); t = np.arange(n) / R
    return (np.sin(2 * np.pi * 1318 * t) + 0.5 * np.sin(2 * np.pi * 1975 * t)) * np.exp(-t * 5) * 0.35

def build(events, total, music, out):
    n = int(total * R) + R
    y = np.zeros(n)
    for t, s in events:
        i = int(t * R); y[i:i + len(s)] += s[: n - i]
    y = np.clip(y, -1, 1)
    sfx = out + '.sfx.wav'
    with wave.open(sfx, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((y * 32767).astype('<i2').tobytes())
    fade = max(total - 1.2, 0)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', sfx, '-stream_loop', '-1', '-i', music, '-filter_complex',
        f"[0:a]aformat=channel_layouts=stereo,asplit=2[s][sc];[1:a]atrim=0:{total},volume=-12dB,afade=t=in:d=0.6,afade=t=out:st={fade}:d=1.2[m];"
        f"[m][sc]sidechaincompress=threshold=0.02:ratio=5:attack=10:release=250[md];[s][md]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
        '-map', '[a]', '-t', str(total), '-ar', '48000', out], check=True)
