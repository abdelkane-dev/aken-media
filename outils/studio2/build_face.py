"""Montage « face caméra » : python3 build_face.py <nom> <clip.mp4> <sortie.mp4>
Clip généré (Canva H3 Max, 768x1344) + habillage face.template.html + bruitages + musique basse sous la voix. La vidéo finit sur Abdoul, sans carte de fin.
seg = (début, fin, "texte") relevés avec ffmpeg silencedetect ; *mot* = mot en couleur."""
import json, subprocess, sys
import sfx
from videos_face import FACE
Y = '#FFC23C'
def caps(segs, maxw):
    out = []
    for a, b, txt in segs:
        ws = txt.split(); n = sum(len(w) for w in ws); t = a; words = []
        for w in ws:
            words.append(dict(t=w.strip('*').replace('_', '\u00a0'), at=round(t, 3), c=Y if w.startswith('*') else '#fff')); t += (b - a) * len(w) / n
        groups = [words[i:i + maxw] for i in range(0, len(words), maxw)]
        for g in groups: out.append(dict(at=g[0]['at'], to=b + .45, w=g))
    for x, y in zip(out, out[1:]): x['to'] = min(x['to'], y['at'])
    return out
name, clip, out = sys.argv[1:]
V = FACE[name]; dur = V['dur']
conf = dict(caps=caps(V['seg'], V.get('maxw', 3)), cards=V['cards'], dur=dur)
open(f'_{name}.html', 'w').write(open('face.template.html').read().replace('/*CONF*/null', json.dumps(conf, ensure_ascii=False)))
subprocess.run(['node', 'render.js', f'_{name}.html', f'build/{name}.mov', '24', str(dur), 'alpha'], check=True)
ev = []
for t in V['cuts']: ev.append((max(t - .2, 0), sfx.whoosh(.4) * .8))
for t in V['hits']: ev.append((t, sfx.hit() * .7))
for c in V['cards']: ev.append((c['at'], sfx.pop() * .7))
import numpy as np, wave
n = int((dur + 1) * sfx.R); y = np.zeros(n)
for t, s in ev: i = int(t * sfx.R); y[i:i + len(s)] += s[:n - i]
with wave.open(f'build/{name}.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sfx.R); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
z = '+'.join(f'{k}*between(t,{a},{b})' for a, b, k in V['zoom']) or '0'
G = V.get('garder'); bas = V.get('bas', 0)
if G:  # montage serré : on ne garde que les morceaux utiles
    cut = ''.join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-.02:.3f}:d=0.02[s{i}];" for i, (a, b) in enumerate(G))
    cut += ''.join(f'[v{i}][s{i}]' for i in range(len(G))) + f'concat=n={len(G)}:v=1:a=1[v][a]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', clip, '-filter_complex', cut, '-map', '[v]', '-map', '[a]', '-r', '24', '-crf', '14', '-c:a', 'pcm_s16le', f'build/{name}.cut.mov'], check=True)
    clip = f'build/{name}.cut.mov'
fc = (f"[0:v]fps=24,scale=w='2*trunc(1098*(1+{z})/2)':h='2*trunc(1922*(1+{z})/2)':flags=lanczos:eval=frame,crop=1080:1920:(iw-1080)/2:(ih-1920)*{1 if bas else 0.35},unsharp=5:5:0.5,setsar=1,tpad=stop_mode=clone:stop_duration=5[v];"
      f"[v][1:v]overlay=format=auto,format=yuv420p[o];"
      f"[0:a]aformat=channel_layouts=stereo:sample_rates=48000,apad,asplit=2[a0][k];[2:a]aformat=channel_layouts=stereo:sample_rates=48000,volume=0.45[a1];"
      f"[3:a]aformat=channel_layouts=stereo:sample_rates=48000,atrim=0:{dur},volume={V.get('musique', -15)}dB,afade=t=out:st={dur-0.7:.2f}:d=0.7[m];[m][k]sidechaincompress=threshold=0.05:ratio=4:attack=15:release=300[a2];"
      f"[a0][a1][a2]amix=inputs=3:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', clip, '-i', f'build/{name}.mov', '-i', f'build/{name}.wav', '-i', 'assets/musique.wav', '-filter_complex', fc,
  '-map', '[o]', '-map', '[a]', '-t', str(dur), '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out], check=True)
