"""Détoure la mascotte (fond uni ~13,13,13) d'une image : python3 cutout.py in.png out.png [y_min]"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
src, out = sys.argv[1], sys.argv[2]
ymin = int(sys.argv[3]) if len(sys.argv) > 3 else 0
im = np.array(Image.open(src).convert('RGB')).astype(int)
d = np.abs(im - 13).max(axis=2)
m = d > 3
m[:ymin] = False
m = ndi.binary_closing(m, iterations=4)
m = ndi.binary_fill_holes(m)
lab, n = ndi.label(m)
sizes = ndi.sum(m, lab, range(1, n + 1))
m = lab == (1 + int(np.argmax(sizes)))
m = ndi.binary_opening(m, iterations=1)
a = ndi.gaussian_filter(m.astype(float), 1.2)
a = np.clip((a - 0.35) / 0.4, 0, 1)
rgba = np.dstack([im.astype(np.uint8), (a * 255).astype(np.uint8)])
ys, xs = np.where(a > 0.02)
box = (max(xs.min() - 10, 0), max(ys.min() - 10, 0), min(xs.max() + 10, im.shape[1]), min(ys.max() + 10, im.shape[0]))
Image.fromarray(rgba).crop(box).save(out)
print(out, box)
