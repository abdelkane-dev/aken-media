#!/bin/bash
# Rendu "vraie caméra" sur toute l'image : contraste local de l'IA réduit, peau moins orange,
# hautes lumières douces, léger halo, passage en 1080 de large, grain fin de capteur.
# Usage : rendu_telephone.sh entree.mp4 sortie.mp4 [contraste local, défaut -0.40] [grain, défaut 8] [saturation globale, défaut 0.78] [saturation peau, défaut -0.32]
# Image de départ déjà sobre (méthode « image d'abord ») : -0.20 7 0.95 -0.18
K=${3:--0.40}; G=${4:-8}; S=${5:-0.78}; P=${6:--0.32}
ffmpeg -v error -y -i "$1" -filter_complex "[0:v]unsharp=13:13:$K:7:7:0,huesaturation=colors=r+y:saturation=$P:strength=1,eq=saturation=$S,curves=master='0/0.02 0.5/0.49 0.85/0.81 1/0.95',split[a][b];[b]gblur=sigma=12,curves=master='0/0 0.7/0 1/0.35'[h];[a][h]blend=all_mode=screen:all_opacity=0.35,scale=1080:-2:flags=lanczos,noise=c0s=$G:c0f=t:c1s=2:c1f=t:c2s=2:c2f=t,gblur=sigma=0.45,format=yuv420p[v]" -map "[v]" -map 0:a? -c:v libx264 -preset veryfast -crf 19 -c:a copy -movflags +faststart "$2"
