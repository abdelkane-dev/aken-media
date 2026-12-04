"""Vidéo « faux chat WhatsApp » : python3 build_chat.py <nom>   (sortie : build/<nom>.mp4)"""
import json, os, subprocess, sys, importlib
import sfx
from videos_chat import VIDEOS
from videos_kinetic import KINETIC
VIDEOS = {**VIDEOS, **KINETIC}
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, 'build'); os.makedirs(B, exist_ok=True)
name = sys.argv[1]; C = VIDEOS[name]
tpl = 'kinetic.template.html' if 'beats' in C else 'chat.template.html'
html = open(os.path.join(HERE, tpl), encoding='utf-8').read().replace('/*CONF*/null', json.dumps(C, ensure_ascii=False))
page = os.path.join(HERE, f'_{name}.html'); open(page, 'w', encoding='utf-8').write(html)
silent = os.path.join(B, f'{name}_v.mp4')
subprocess.run(['node', os.path.join(HERE, 'render.js'), page, silent, '30', str(C['dur'])], check=True, cwd=HERE)
ev = [(0.02, sfx.whoosh(0.5, True)), (C['end'] - 0.05, sfx.whoosh(0.45, False)), (C['end'] + 0.55, sfx.ding())]
for b in C.get('beats', []):
    ev.append((b['at'], sfx.hit()))
for m in C.get('msgs', []):
    if 'typ' in m:
        t = m['typ']
        while t < m['at'] - 0.05:
            ev.append((t, sfx.tick())); t += 0.32
    ev.append((m['at'], sfx.pop(*( (620, 980) if m['side'] == 'out' else (880, 1500) ))))
audio = os.path.join(B, f'{name}_a.m4a')
sfx.build(ev, C['dur'], os.path.join(HERE, 'assets', 'musique.wav'), audio)
out = os.path.join(B, f'{name}.mp4')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', silent, '-i', audio, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
print(out)
