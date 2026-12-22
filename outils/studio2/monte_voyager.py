"""Montage final « Voyager » : monte_voyager.py dossier_plans accroche.mp4 fin.mp4 voix.wav habillage.mov sortie.mp4  (plans cadencés à 25 i/s)"""
import sys, subprocess, wave, numpy as np, sfx
D, h, e, voix, ov, out = sys.argv[1:]; F = 55.0
P = [(h, 0), (f'{D}/s1.mp4', 4.84), (f'{D}/s3a.mp4', 11.36), (f'{D}/s3b.mp4', 13.56), (f'{D}/s2b.mp4', 26.2), (f'{D}/s3c.mp4', 28.44), (f'{D}/s4.mp4', 38.96), (f'{D}/s6.mp4', 48.76), (e, 50.56)]
ev = [(t - .15, sfx.whoosh(.35) * .55) for t in (6.9, 15.98, 27.44, 30.6, 33.5, 40.75, 44.24)] + [(t, sfx.hit() * .55) for t in (10.4, 27.5, 31.6, 48.0)] + [(t, sfx.pop() * .5) for t in (17.05, 19.8, 22.7, 34.4, 36.45, 51.4)]
n = int((F + 1) * sfx.R); y = np.zeros(n)
for t, s in ev: i = int(t * sfx.R); y[i:i + len(s)] += s[:n - i]
with wave.open(out + '.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sfx.R); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
c = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=black:s=1080x1920:r=25:d={F}']
for f, _ in P: c += ['-i', f]
k = len(P); c += ['-i', ov, '-i', voix, '-i', out + '.wav', '-stream_loop', '-1', '-i', 'assets/musique.wav']
g = ''; b = '0:v'
for i, (_, t) in enumerate(P, 1): g += f'[{i}:v]setpts=PTS-STARTPTS+{t}/TB[p{i}];[{b}][p{i}]overlay=eof_action=pass[b{i}];'; b = f'b{i}'
g += f'[{b}]eq=contrast=1.03:saturation=.97,noise=alls=4:allf=t[n];[n][{k+1}:v]overlay,format=yuv420p[v];'
g += f'[{k+2}:a]aresample=48000,asplit[v1][v2];[{k+4}:a]aresample=48000,volume=.13,atrim=0:{F},afade=t=out:st={F-1.2}:d=1.2[m];[m][v2]sidechaincompress=threshold=.05:ratio=4:attack=15:release=300[md];[{k+3}:a]aresample=48000,volume=.35[s];[v1][md][s]amix=3:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]'
subprocess.run(c + ['-filter_complex', g, '-map', '[v]', '-map', '[a]', '-t', str(F), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
