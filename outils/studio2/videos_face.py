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
}
