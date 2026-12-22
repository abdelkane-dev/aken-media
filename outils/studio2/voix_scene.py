"""Colle une voix enregistrée ailleurs à la scène filmée : python3 voix_scene.py voix.wav sortie.wav [tempo]
1. projection : intonation plus large et plus haute, accents renforcés, timbre d'une voix portée (moins de grave sourd, plus de 500-4000 Hz)
2. densité : compression parallèle + légère saturation
3. pièce : premières réflexions d'un petit bureau (source-image, sans pré-délai) + queue courte ; 4. bruit de fond continu de la pièce."""
import sys, numpy as np, parselmouth as P
from parselmouth.praat import call
from scipy import signal as S
from scipy.io import wavfile
src, out = sys.argv[1:3]; TEMPO = float(sys.argv[3]) if len(sys.argv) > 3 else 1.06; HAUT = float(sys.argv[4]) if len(sys.argv) > 4 else 2.2
R = 48000; rng = np.random.default_rng(7); db = lambda x: 10 ** (x / 20)
# 1a. intonation
s = P.Sound(src); m = call(s, 'To Manipulation', .01, 65, 260); pt = call(m, 'Extract pitch tier'); n = call(pt, 'Get number of points')
f = np.array([call(pt, 'Get value at index', i) for i in range(1, n + 1)]); t = np.array([call(pt, 'Get time from index', i) for i in range(1, n + 1)])
med = np.median(f); st = np.clip(12 * np.log2(f / med), -5, 8); new = np.where(st > 0, st * 1.15, st * 1.0) + HAUT
nt = call('Create PitchTier', 'p', 0, s.duration)
for a, b in zip(t, new): call(nt, 'Add point', float(a), float(med * 2 ** (b / 12)))
call([m, nt], 'Replace pitch tier'); d = call('Create DurationTier', 'd', 0, s.duration); call(d, 'Add point', 0, 1 / TEMPO); call([m, d], 'Replace duration tier')
o = call(m, 'Get resynthesis (overlap-add)'); x = S.resample_poly(o.values[0], R, int(o.sampling_frequency)); N = len(x)
# 1b. accents : plus fort quand la voix monte
g = np.interp(np.arange(N) / R, t / TEMPO, np.clip(st * .7, -2, 4)); g = S.filtfilt(*S.butter(2, 6 / (R / 2)), g); x = x * db(g)
# 1c. timbre d'une voix projetée
x = S.sosfiltfilt(S.butter(2, 85, 'hp', fs=R, output='sos'), x)
B = [(80, 160), (160, 300), (300, 600), (600, 1200), (1200, 2500), (2500, 5000), (5000, 8000), (8000, 14000)]
CIBLE = np.array([-13, -7, -4.3, -6, -9, -12.5, -19, -26.])
def bandes(y):
    F, T, Z = S.stft(y, R, nperseg=2048); Q = abs(Z) ** 2; e = Q.sum(0); q = Q[:, e > np.percentile(e, 50)].mean(1)
    return np.array([10 * np.log10(q[(F >= a) & (F < b)].sum() / q.sum()) for a, b in B])
avant = bandes(x); dg = np.clip((CIBLE - avant) * .75, -8, 8); c = [np.sqrt(a * b) for a, b in B]
fr = np.linspace(0, R / 2, 1025); eq = np.interp(np.log(np.maximum(fr, 20)), np.log(c), dg)
x = S.fftconvolve(x, S.firwin2(2049, fr / (R / 2), db(eq)), 'same')
# dé-esseur
s_ = S.sosfiltfilt(S.butter(2, [5000, 9500], 'bp', fs=R, output='sos'), x); env = np.sqrt(S.fftconvolve(s_ ** 2, np.ones(480) / 480, 'same').clip(0)); th = np.percentile(env, 93)
x = x - s_ * (1 - np.minimum(1, (th / np.maximum(env, 1e-9)) ** .6))
# 2. densité
def comp(y, seuil, ratio, att, rel):
    e = np.sqrt(S.fftconvolve(y ** 2, np.ones(240) / 240, 'same').clip(1e-12)); L = 20 * np.log10(e)[::48]; r = np.maximum(0, L - seuil) * (1 - 1 / ratio); a, b = np.exp(-1 / att), np.exp(-1 / rel); z = 0; h = np.zeros(len(r))
    for i, v in enumerate(r): k = a if v > z else b; z = k * z + (1 - k) * v; h[i] = z
    return y * db(-np.interp(np.arange(len(y)), np.arange(len(h)) * 48, h))
actif = lambda y: np.sqrt(np.mean(y[abs(y) > np.percentile(abs(y), 60)] ** 2))
x = x / actif(x) * db(-18); x = comp(x, -22, 2.5, 6, 90) + .5 * comp(x, -34, 8, 3, 60)
x = x / actif(x) * db(-14); x = .7 * x + .3 * np.tanh(2.2 * x) / 2.2 * 1.25
# 3. pièce : 3,6 x 3,2 x 2,8 m, bouche a ~1,1 m du telephone
L, src3, mic = np.array([3.6, 3.2, 2.8]), np.array([1.7, 1.5, 1.2]), np.array([1.5, .45, 1.25]); ir = np.zeros(int(.45 * R)); d0 = np.linalg.norm(src3 - mic)
for i in np.ndindex(7, 7, 7):
    i = np.array(i) - 3
    for p in np.ndindex(2, 2, 2):
        p = np.array(p); im = (1 - 2 * p) * src3 + 2 * i * L; dist = np.linalg.norm(im - mic); refl = abs(i - p).sum() + abs(i).sum(); k = int((dist - d0) / 343 * R)
        if refl and k < len(ir): ir[k] += (.72 ** refl) * d0 / dist * rng.choice([1, 1, -1])
q = np.arange(len(ir)) / R; ir += rng.standard_normal(len(ir)) * np.exp(-6.9 * q / .32) * .012 * (q > .012)
ir = S.sosfilt(S.butter(1, [220, 4200], 'bp', fs=R, output='sos'), ir)
w = S.fftconvolve(x, ir)[:N]; w *= actif(x) / actif(w) * db(-9.5); y = x + w
# 4. fond de piece
b = S.sosfilt(S.butter(1, 350, 'lp', fs=R, output='sos'), rng.standard_normal(N)); b2 = S.sosfilt(S.butter(1, [300, 5000], 'bp', fs=R, output='sos'), rng.standard_normal(N))
fond = b / b.std() + .35 * b2 / b2.std(); y = y / actif(y) * db(-15) + fond / fond.std() * db(-54)
pk = abs(y).max(); y = np.where(abs(y) > .7, np.sign(y) * (.7 + .24 * np.tanh((abs(y) - .7) / .24)), y)
wavfile.write(out, R, (y * 32767).astype('<i2'))
print('hauteur', round(med), '->', round(med * 2 ** (2.2 / 12)), 'Hz | crête', round(pk, 2), '| durée', round(N / R, 2)); print('avant', avant.round(1)); print('après', bandes(y).round(1))
