"""Assemble des phrases de voix : assemble_voix.py sortie.wav tempo f1.wav:pause f2.wav:pause ...  (silences de bord coupés, niveaux égalisés)
Écrit aussi sortie.json : début/fin de chaque phrase, pour caler habillage et bouche."""
import sys, json, subprocess, numpy as np, librosa, soundfile as sf
out, tempo = sys.argv[1], float(sys.argv[2]); R = 48000; y = []; T = []; n = 0
for a in sys.argv[3:]:
    f, p = a.rsplit(':', 1); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-af', f'atempo={tempo}', '-ar', str(R), '-ac', '1', '/tmp/_p.wav'], check=True)
    x, _ = librosa.load('/tmp/_p.wav', sr=R); iv = librosa.effects.split(x, top_db=38, frame_length=1024, hop_length=256)
    x = x[max(0, iv[0][0] - 1200):iv[-1][1] + 2400]; x = x / np.sqrt(np.mean(x[abs(x) > .01] ** 2)) * .11
    k = 240; x[:k] *= np.linspace(0, 1, k); x[-960:] *= np.linspace(1, 0, 960)
    T.append(dict(f=f, a=round(n / R, 3), b=round((n + len(x)) / R, 3))); y += [x, np.zeros(int(float(p) * R))]; n += len(x) + int(float(p) * R)
y = np.concatenate(y); sf.write(out, y / max(1, abs(y).max() / .95), R); json.dump(T, open(out.replace('.wav', '.json'), 'w'), indent=0)
for t in T: print(t)
