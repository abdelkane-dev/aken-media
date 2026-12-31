# Méthode vidéo IA (31 décembre 2026)

Synthèse des méthodes publiées par MiniMax (guide officiel du modèle H3), Canva (guide de production « film libre » H3 Max) et Fuser (tests réels), adaptée aux remarques d'Abdoul. À relire avant chaque génération.

## Règle d'Abdoul
Une vidéo = UN seul décor et un seul cadre. On ne change ni de lieu ni de plan sans raison dans l'histoire. Le décor change d'une vidéo à l'autre. (Annule le découpage en quatre lieux du 5 janvier.)

## Écrire la consigne, dans cet ordre
1. **Cadre et style** : type d'image, taille du plan, position de la personne. Ce qui ne doit pas changer (visage, coupe, sweat, lunettes, meubles).
2. **Une seule action physique par plan**, avec un début et une fin visibles. Décrire des forces et des matières (« le coussin s'enfonce sous son poids »), pas des adjectifs.
3. **Caméra** : un seul mouvement, avec amplitude et vitesse (« small amplitude, slow speed »), ou « static shot ». Ajouter « one continuous shot, no cuts ».
4. **Lumière** : source, direction, stabilité. Une seule lumière, la même du début à la fin.
5. **Lieu par couches** : objets proches, moyens, lointains. Jamais vide ni « showroom ». Des traces de vie, à leur vraie taille.
6. **Son** : trois ou quatre bruits du lieu, par ordre d'importance. Musique ajoutée au montage.
7. **Interdits** en phrases simples : pas de texte à l'écran, pas de coupe. Pas de mots de qualité (« 8K », « ultra réaliste »).

## Règles de tournage
- Paroles : 3 mots par seconde au maximum, jamais une phrase à cheval sur une coupe. Placer l'action courte avant, sinon la phrase arrive trop tard.
- Chaque image de référence a un seul rôle : portrait = visage et coupe.
- Mains : contact avant de soulever, pose avant de lâcher. Un état atteint reste (assis, posé, ouvert).
- Tête entière dans le cadre avec de l'air au-dessus.
- Un clip dure 15 s au plus : pour une minute, répéter mot pour mot la description du décor, de la lumière et des habits dans chaque clip.

## Contrôle avant envoi (tout doit passer)
Visage identique au portrait ; bouche et dents image par image ; mains et doigts ; objets (formes, tailles, rien n'apparaît ni ne disparaît) ; lumière stable ; peau 40 à 50 % de saturation ; couleurs de l'image 9 à 30 % ; texture face à un vrai concurrent ; mouvements ni figés ni trop vifs ; synchro voix. Puis `outils/studio2/rendu_telephone.sh`.

## Consigne du test « salon »
Référence : portrait seul. 9:16, 768p, 8 s, une phrase courte.

> Live-action, a medium close-up of the young man from the reference image, at eye level, seated slightly left of center on a grey woven-fabric sofa in a modern apartment living room. Keep his face, short hair, thin moustache and chin beard exactly as in the reference; black cotton hoodie, black sunglasses resting on his head. He leans forward, the cushion sinking under his weight, rests one forearm on his knee and rubs the back of his neck with the other hand, glances down, then looks into the lens and speaks quietly with small, relaxed mouth movements. Static shot, very slight handheld sway with small amplitude at slow speed. One continuous shot, no cuts. Soft overcast daylight from a large window on the left, about 45 degrees and slightly above eye level, steady; the right side of his face falls into gentle shadow and the room behind is a little darker. Matte skin with visible pores, small marks and neutral undertones. Near: a wooden coffee table edge with a half-full glass of water and a phone charger cable. Behind: a crumpled cushion, a plain light-grey painted wall with faint roller texture, a low wooden shelf with a few books, a green plant, a grey curtain, slightly out of focus. Muted colors. Sound: quiet room tone, fabric rustling, a ceiling fan, faint distant street. No music. No on-screen text.

## Sources
- MiniMax, guide officiel : huggingface.co/MiniMaxAI/MiniMax-H3 (docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)
- Fuser : fuser.studio/articles/minimax-h3-prompt-guide
- Canva : guide de production vidéo du connecteur
