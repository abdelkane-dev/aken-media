# Vidéos « Abdoul à l'écran ». Aucun prix, aucun client inventé. Personnage généré par IA à partir de ses selfies : drapeau IA obligatoire.
# zoom = (début, fin, facteur) ; garder = morceaux du clip conservés (coupe les blancs) ; bas=1 cadre par le bas (cache le haut de l'image).
FACE = {
 "face-ia-dev": dict(dur=13.5, garder=[(0, 5.25), (6.3333, 8.125), (8.5417, 15.04)], cuts=[3.875, 7.04, 10.75], hits=[0.16, 5.5, 9.99],
  zoom=[(0, 5.25, .10), (5.25, 7.0417, .26), (7.0417, 9.9, .10), (9.9, 10.75, .16)], bas=1,
  seg=[(0.16, 0.40, "*Non."), (0.74, 3.46, "L'intelligence artificielle ne va pas *remplacer les *développeurs"),
       (4.09, 5.04, "Elle *écrit *du_code"), (5.54, 6.79, "Mais elle ne_connaît_pas *ton_client"),
       (7.26, 7.56, "Moi,"), (7.91, 9.35, "je l'utilise pour aller *plus *vite"), (9.99, 10.33, "*Et *toi ?")],
  cards=[dict(cls='code', at=4.0, to=5.2, x=30, y=120, rot=-2, type=.9, html="function boutique() {\n  return <Panier />;\n}"),
         dict(cls='cta', at=10.95, to=13.6, x=165, y=1270, rot=0, html="Réponds en commentaire"),
         dict(cls='sig', at=11.3, to=13.6, x=300, y=1410, rot=0, html="Abdoul, développeur · akendev.com")]),
 # Version finale : 3 scènes vidIQ (MiniMax H3) assemblées + voix clonée (changeur de voix ElevenLabs, même rythme que la voix d'origine)
 "face-ia-dev-2": dict(dur=12.15, cuts=[3.917, 7.0, 10.45], hits=[0.12, 5.1, 9.89],
  zoom=[(0, 0.55, .22), (0.55, 3.9167, .04), (3.9167, 5.05, .14), (5.05, 7.0, .30), (7.0, 9.45, .06), (9.45, 10.45, .30), (10.45, 12.3, .10)],
  seg=[(0.12, 0.40, "*Non."), (0.68, 3.68, "L'intelligence artificielle ne va pas *remplacer les *développeurs"),
       (3.95, 4.95, "Elle *écrit *du_code"), (5.1, 6.79, "mais elle ne_connaît_pas *ton_client"),
       (7.20, 7.54, "Moi,"), (7.65, 9.02, "je l'utilise pour aller *plus *vite"), (9.89, 10.37, "*Et *toi ?")],
  cards=[dict(cls='code', at=4.1, to=5.05, x=30, y=120, rot=-2, type=.7, html="function boutique() {\n  return <Panier />;\n}"),
         dict(cls='cta', at=10.85, to=12.3, x=165, y=1270, rot=0, html="Réponds en commentaire"),
         dict(cls='sig', at=11.05, to=12.3, x=300, y=1410, rot=0, html="Abdoul, développeur · akendev.com")]),
}
