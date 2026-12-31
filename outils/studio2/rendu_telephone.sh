#!/bin/bash
# Rendu "vrai téléphone" : peau moins orange, reflets adoucis, piqué réduit, grain fin.
# Usage : rendu_telephone.sh entree.mp4 sortie.mp4 [saturation peau, défaut -0.32]
S=${3:--0.32}
ffmpeg -v error -y -i "$1" -vf "huesaturation=colors=r+y:saturation=$S:strength=1,eq=saturation=0.92:contrast=0.97,curves=master='0/0.025 0.5/0.49 0.85/0.80 1/0.95',gblur=sigma=0.55,noise=c0s=7:c0f=t+u:c1s=3:c1f=t:c2s=3:c2f=t,format=yuv420p" -c:v libx264 -preset medium -crf 20 -c:a copy -movflags +faststart "$2"
