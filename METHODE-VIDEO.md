# Méthode vidéo IA (version 2, 31 décembre 2026)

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

## Veille permanente (demande d'Abdoul)
La base n'est jamais finie. À chaque session vidéo et à chaque routine : au moins une recherche neuve (YouTube, Instagram, TikTok, X, Reddit, LinkedIn, Facebook, forums moins connus), croiser deux sources avant d'en faire une règle, tester, puis noter ici ce qui a marché ou non, avec la date.

## Apports des réseaux (31 déc. 2026, à tester)
- **Image d'abord, vidéo ensuite** (plusieurs tutoriels YouTube) : fabriquer une première image réaliste, la contrôler en zoomant, corriger ses défauts, puis l'animer comme première image. Une image artificielle donne une vidéo artificielle, et un défaut de l'image devient une erreur dans la vidéo.
- **Action déjà commencée** dès la première image ; jamais une personne qui pose.
- **Jeu retenu** : clignements, respiration, petits transferts de poids. Un commentaire décrit l'effet « zombie » des gens trop lents ; un autre le regard vitreux des gros plans : couper avant que le regard se fige, faire bouger les yeux.
- Peau : pores, duvet, ridules, ligne de cheveux naturelle et irrégulière. Flou de mouvement naturel.
- Signes qui trahissent l'IA : lueur chaude partout, lieu trop propre, habits assortis, caméra parfaitement fixe, mots « cinematic » et « 8K ».
- H3 avec simple image de référence : plusieurs utilisateurs de Reddit signalent une peau floue ou plastique, certains préfèrent partir d'une première image. Les réglages avancés (LoRA réalisme, nombre d'étapes) demandent un PC puissant et ne sont pas offerts par vidIQ.
- Contradiction notée : un tutoriel conseille plusieurs plans ; Abdoul veut un seul cadre. La règle d'Abdoul prime.

## Marche à suivre du test « salon » (remplace l'envoi direct du portrait)
1. Image : lui dans le salon, à partir du portrait (12 crédits), action déjà en cours. Contrôler le visage face au portrait, la peau, les mains, les objets. Refaire si un défaut est visible.
2. Vidéo : cette image comme première image, 6 s en 768p (36 crédits), consigne centrée sur le mouvement et le son, sans redécrire l'image.
3. Voix Guillaume, ambiance, rendu caméra, contrôle, envoi.

## RÈGLE : son vrai visage, jamais redessiné (1er janv. 2027)
- Tout générateur d'image refait son squelette (mâchoire carrée, visage allongé), même avec ses vraies photos en référence. Refusé : « mon image à l'identique au millimètre près ».
- Refusé aussi : coller sa photo découpée sur un autre décor. Angle, distance et lumière différents = « ils n'appartiennent pas au même monde ».
- Méthode retenue (`outils/studio2/vrai_visage_scene.py`) : 1) scène complète cohérente générée avec un corps vu de face ; 2) son VRAI visage posé dessus (sourcils, yeux, nez, bouche, barbe, mâchoire), même angle, échelle uniforme, aucune déformation ; 3) peau de la scène ramenée à sa vraie couleur, lumière de la fenêtre, ombre sous la mâchoire, grain commun ; 4) comparaison côte à côte avec la vraie photo.
- Contre l'effet « copié-collé » : reprendre le relief de lumière de la scène (basses fréquences) et garder les détails du vrai visage ; ramener la netteté du visage à celle du corps (il était 2 fois plus net) ; monter la vraie peau jusqu'aux cheveux pour ne pas avoir de raccord sur le front ; cou et oreilles à la teinte des joues ; aucun liseré clair au bord.
- Règle des monteurs : l'angle et la direction de lumière ne se corrigent pas après coup, il faut les choisir justes dès le départ. Sources : photoshoponline.tv/guides/photo-compositing-guide, removebg.ltd/blog/how-to-make-cutouts-look-realistic.
- Cheveux : ligne de front nette mais naturelle, pas parfaitement droite.
- Son visage est plutôt rond, mâchoire douce, regard calme. Ne rien affiner ni embellir.
- Risque restant : l'animation par IA peut encore déformer. Comparer plusieurs images de la vidéo à la vraie photo avant de la montrer.

### Visage de référence (1er janv. 2027)
- Refusé : redessiner sa tête par IA à partir de sa vidéo de nuit (« cette tête bizarre de moi quand il faisait nuit »). Ne plus utiliser cette vidéo comme modèle de visage, seulement pour ses gestes.
- **Référence : la tête de l'image du canapé au visage affiné** (« 90 % bon »), joues affinées d'environ 3 %. Ne pas la faire redessiner.
- Nouvelle posture = reprendre cette tête ENTIÈRE (cheveux compris) sur un corps généré dans le MÊME salon, même lumière. Une seule transformation pour toute la tête (taille, rotation pour remettre les yeux à l'horizontale), cheveux fondus en assombrissant le mur, cou d'origine gardé et recoloré, ombre sous le menton, grain commun.
- **Ne jamais l'embellir** (« je suis un humain normal, pas James Bond ») : pas de critères de beauté, pas de mâchoire dessinée, de peau lisse, de regard perçant ni de lèvres roses. Vrais traits vus sur ses photos : paupières un peu lourdes, yeux très foncés, sourcils épais et un peu irréguliers, moustache clairsemée, petites marques de peau, lèvres brun-rosé, contour des cheveux irrégulier.
- **Modèles autorisés : ses deux vraies photos seulement (t-shirt noir de jour, t-shirt jaune).** La photo en toge de diplômé est une image IA : ce n'est pas lui, ne jamais s'en servir.
- Contour des cheveux : boucher seulement les petits trous, en suivant sa ligne existante. Ne jamais redessiner la coupe (« une coupe bizarre »).
- Taille de la tête : un visage repris d'un selfie est trop gros pour un corps vu à 2,5 m ; réduire d'environ 8 % en déformant aussi le mur autour, sans découpe.
- Peau : mesurer la couleur des mains et y ramener visage et cou ; côté fenêtre plus clair, côté pièce plus sombre.
- **Expression de référence : la photo t-shirt jaune** (« c'est ça, mes lèvres normales »). Reprendre yeux, sourcils, nez et bouche ENSEMBLE, d'un seul bloc, pour que l'expression se tienne. La bouche de la photo t-shirt noir est refusée (« l'air de serrer les lèvres »). Sourcils montés au milieu = refusé (« tu supplies comme un chien abattu »). Jamais de demi-sourire bouche fermée : quand il sourit, il montre les dents.
- Symétrie : mesurer gauche et droite (tempes, sourcils, mâchoire) et équilibrer ; fermer une tempe oblige à vérifier l'autre.
- Ne pas déformer sa bouche, ses sourcils ni ses yeux par retouche (« c'est plus moche que mon vrai visage »). Teint : décalage uniforme seulement, sans aplatir le relief. L'expression changera dans la vidéo, par le mouvement.
- Quand il dit « 90 % bon », ne changer que le point cité.

## Ses vrais gestes (vidéo de 20 s envoyée le 1er janv. 2027, gardée hors dépôt)
- Index levé près du visage pour appuyer une idée, puis main ouverte.
- Le regard part sur le côté quand il réfléchit, puis revient à la caméra.
- Sourire large et franc entre deux phrases, lèvres pincées quand il hésite.
- La tête s'incline un peu, les épaules restent basses. À reprendre dans les consignes d'animation.
- Vidéo trop sombre pour servir d'image de départ : visage pris sur ses photos de jour.

## Retours d'Abdoul, suite (1er janv. 2027) : 80 %, puis visage perdu
- 80 % sur l'image du salon refaite depuis ses vraies photos (Canva).
- Il veut : caméra moins proche, lui fondu dans le décor, gestes humains et lents en travaillant ; visage légèrement affiné ; lunettes seulement quand elles vont avec la scène.
- Tête raide face caméra sur un corps penché = posture bizarre. Canapé profond = il paraît plus gros : préférer une chaise ou une table, dos droit détendu.
- **Échec** : la correction de posture par l'image vidIQ (gpt_image_2_6) a changé son visage (« c'est plus moi »). Clip de 36 crédits lancé dessus, refusé et jamais montré comme bon.
- **Règle** : ne jamais animer une image qu'il n'a pas validée. Montrer, attendre son oui, puis animer.
- Canva gratuit : environ 5 images puis la limite bloque (erreur « jobId » manquant).

## Retour d'Abdoul sur le salon (1er janv. 2027) : « reprends tout »
- Air bizarre, sourcils et barbe « dessinés à la main et collés ». Causes trouvées : photo de départ déjà retouchée par une IA, consigne « sourcils levés » (front plissé), cadrage selfie qui déforme.
- **Ne plus jamais repartir de l'ancien portrait.** Partir de ses vraies photos : la photo au t-shirt jaune d'abord (visage), celle de nuit ensuite (cheveux, poils). Donner une seule photo principale et demander de la modifier garde mieux le visage que mélanger quatre photos.
- **Lunettes : plus obligatoires**, sans lunettes par défaut.
- Poils : demander des poils fins séparés, clairsemés, peau visible entre eux, aucun contour. Expression : front lisse, sourcils au repos.
- Cadrage : caméra posée à hauteur des yeux, bras baissés, plus de selfie à bout de bras. Rideau fermé.
- Toujours comparer l'image à deux vraies photos, en gros plan, avant d'animer.

## Résultat du test « salon » (1er janv. 2027)
- **Ce qui a marché** : modifier sa vraie photo en ne changeant que le lieu (Canva, génération d'image gratuite), puis animer cette image (vidIQ H3, 768p, 6 s, 36 crédits). Visage gardé, lumière douce de côté, couleurs sobres. Saturation moyenne 16,8 % brute (38 % dans l'ancien essai), 1 % de pixels très saturés (17 % avant).
- **Rendu caméra à alléger** sur une image déjà sobre, sinon la peau devient grise : `rendu_telephone.sh entrée sortie -0.20 7 0.95 -0.18`.
- Silence au milieu : accéléré 1,5 fois pendant que la bouche est fermée, sans coupe visible.
- **À corriger** : dents encore un peu trop blanches, avec un petit vide sur une image ; légère teinte verte dans les blancs ; vue brumeuse par la fenêtre, pas très Bamako (préférer un rideau fermé ou une fenêtre surexposée).
- Technique : le téléchargement des exports Canva est bloqué ici ; passer le lien d'export à `vidiq_upload_image`.
- Budget : 6 crédits par seconde à l'écran, soit 360 pour 1 minute, alors que le mois en donne 150 + 20 par jour réclamé.
- Veille du jour (X, Reddit) : décrire les gestes secs dans le temps, clignements irréguliers, petite respiration avant de parler, cadre tenu à bout de bras ; corriger l'image avant de refaire une vidéo.

## Sources
- YouTube : watch?v=21nxuYusd24 (ce qui trahit un clip IA), wCxJKj9vXys (CyberJungle), siSbmD15Imc, kvf2lRSGixg, 6zeremfeank (première image et vidéo de référence)
- Instagram : reel Decb_3AlIts (12 signes qui trahissent l'IA) ; Reddit : r/StableDiffusion 1vygmwv et 1wmtmfz (peau plastique H3)
- MiniMax, guide officiel : huggingface.co/MiniMaxAI/MiniMax-H3 (docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md)
- Fuser : fuser.studio/articles/minimax-h3-prompt-guide
- Canva : guide de production vidéo du connecteur

## Scène développeur au bureau (1er janvier)
- Quand la tête « se fait trop remarquer », ne plus retoucher l'ancienne image : régénérer toute la scène d'un coup (corps, lumière, décor) avec 3 références : photo t-shirt jaune, photo t-shirt noir, dernier portrait corrigé. 12 crédits.
- Pose : assis de trois quarts au bureau, main sur le clavier, tête tournée vers la caméra, cadrage à 2 m, hauteur des yeux.
- Coupe demandée : dégradé bas et doux, deux semaines de repousse, tempes pleines des deux côtés, pattes fondues dans la barbe.
- Finition locale gratuite (`outils/studio2/finition_bureau.py`) : tête -7 %, peau moins orange sur visage, cou, bras et mains ensemble.
- Canva (image gratuite) toujours en panne ce jour.
- **La bouche change selon la situation** (« les lèvres changent de forme en fonction des circonstances ») : ne pas recopier la même bouche fermée partout. Scène où il va parler : lèvres légèrement entrouvertes, mâchoire un peu descendue (`outils/studio2/bouche_entrouverte.py`). Écoute : fermée et souple. Surprise : plus ouverte. Sourire : on voit les dents.
- **Lèvres : moins pulpeuses mais RELÂCHÉES, jamais serrées** (« tu as l'air de vouloir serrer les lèvres, c'est pas naturel »). Image de départ : bouche fermée souple, lèvres affinées d'environ 15 %, rose atténué (`outils/studio2/levres_naturelles.py`).

## Essai bureau animé (1er janvier) : ce qui marche
- MiniMax H3, 768p, 5 s, image de départ validée : visage, dégradé et gestes stables du début à la fin. Regard vers l'ordinateur, puis vers la caméra, puis main ouverte : très naturel.
- Défaut : l'IA ajoute un sourire bouche fermée dans les silences. À l'avenir : demander un visage sérieux et inquiet (pas « calme, sincère »), une phrase sans virgule longue, et couper les silences au montage.
- Coût réel : 30 (vidéo) + 2 (voix Guillaume) + 1 (transcription).

## Retour sur l'essai bureau : « pas mal », mais la LOGIQUE doit être partout
Contrôle obligatoire avant d'envoyer une image ou une vidéo :
1. **Objet utilisé = objet devant lui.** PC centré face à son torse, écran tourné vers lui, clavier sous ses mains. Jamais de PC tourné « comme si tu montrais ton écran à quelqu'un ».
2. **Un seul écran** ; rien derrière lui qu'il ne pourrait pas utiliser. Meubles parallèles au mur, objets à portée de main, une seule source de lumière.
3. **Corps normal** : corpulent, pas bodybuilder. Épaules tombantes, bras souples, sweat ample.
4. **L'expression suit les mots.** Arnaque, danger, perte = visage sérieux, aucun sourire. Écrire « no smile at any moment » dans la consigne d'animation ; ne plus écrire « calme, sincère » seul (l'IA sourit).
5. **Son vrai sourire** (rare, seulement si la phrase est drôle) : toutes les dents visibles, joues plates, yeux presque immobiles, bref. Jamais de joues gonflées ni de sourire fermé qui dure.
6. **Ses gestes sérieux** : paupières basses, index levé près du visage, regard qui part de côté puis revient, sourcils qui se lèvent d'un coup sur un mot, petite avancée de la tête.

### Prompt « Scène logique » (image)
One realistic vertical smartphone photo of the exact man in the references (same face, not beautified). Developer alone at his desk, sitting squarely facing it, chest parallel to the desk edge; the open black laptop is directly in front of his chest, screen facing HIM, both hands on the keyboard. The camera is a phone standing on the far side of the desk, slightly left of the laptop, at his eye level, 1.8 m away: we see the plain BACK of the laptop lid at the bottom of the frame and he raises his eyes above it to the camera. No other screen anywhere. Ordinary slightly stocky build, NOT muscular: sloping normal shoulders, soft arms, flat relaxed chest, loose black hoodie with natural folds; head in normal proportion. Serious, concerned expression, no smile, cheeks relaxed, brows level, lips of medium thickness, loose, barely apart, neither pressed nor pouting. Short afro, soft low taper fade, two weeks of regrowth, both temples full. Grey wall parallel to the desk, one wooden shelf with upright books and a plant, mug near his right hand, closed notebook beside the laptop. Window with light curtain on the left, all shadows fall to the right. Same skin tone on face, neck, hands. True skin texture, slight grain, no text, no logo.

### Veille du 1er janvier : éviter le sourire bizarre (surtout des blogs de vendeurs, à tester)
- L'expression se fixe d'abord dans l'IMAGE de départ : visage sérieux dès l'image 1, puis animer (invideo.io).
- UNE seule expression et un seul geste par plan ; consigne courte, 3 à 5 points (fal.ai guide Kling Avatar, hailuoai.video, domoai.app).
- Les interdictions seules (« pas de sourire ») sont peu fiables : décrire ce qu'on VEUT voir, par exemple « regard fixe et inquiet, joues au repos » (hackernoon.com, artlist.io).
- Quand l'outil part d'un son, c'est surtout la voix qui commande l'expression : voix plate = visage plat (aide HeyGen). Écrire une phrase qui porte l'émotion.
- Ne pas laisser de long silence dans le plan : c'est là que notre essai a souri.

### Image bureau n° 2 (2 janvier) : en attente de son avis
- Références qui marchent : la TÊTE validée seule (recadrée, sans corps ni décor) + ses deux vraies photos. Donner l'ancienne image entière ferait recopier le torse et le PC de travers.
- Prompt « Scène logique » suivi : PC droit devant lui, un seul écran, corps normal, lumière de gauche. 12 crédits.
- Finition gratuite : `outils/studio2/finition_bureau2.py` (lèvres un peu affinées, peau un peu moins orange). Tête non réduite : déjà proportionnée.

### Sa bouche au repos (2 janvier, mesurée sur ses 12 photos réelles) : règle
- Retour sur l'image 2 : « c'est bien », taille des lèvres bonne, mais « trop serrée et trop étirée sur le côté ».
- Sa vraie bouche : COURTE (environ 1,1 à 1,2 fois la largeur du nez ; l'IA faisait 1,3), lèvre du haut en arc, lèvre du bas ronde au milieu, coins qui tombent légèrement. Jamais une ligne droite et plate : c'est ça qui donne l'air « serré ».
- L'IA étire la bouche à chaque génération : ne pas déformer, poser la vraie forme depuis une de ses photos de face (calage sur la ligne des lèvres, teinte accordée à la peau autour). Script local, photos jamais versionnées.
- Piège : la bouche de la photo t-shirt noir donne un petit sourire en coin une fois posée. Toujours regarder l'image entière, pas seulement le zoom.
- Consigne d'animation à écrire : « small relaxed mouth, softly arched upper lip, corners at rest, lips never stretched or pressed ».
- Correction (même jour) : la bouche copiée depuis une photo au flash a la bonne taille mais « semble un peu fausse » (lumière différente, pas d'ombre aux coins, moustache effacée). Méthode retenue : garder la bouche d'ORIGINE de l'image et la remodeler par points vers la vraie forme (`outils/studio2/remodele_bouche.py`, réglage 0,8). La photo sert de modèle de forme, jamais de morceau à coller.

### RÈGLE ABSOLUE (rappel d'Abdoul, 2 janvier) : chercher en ligne AVANT chaque correction
À CHAQUE remarque de sa part : d'abord une recherche en ligne, ensuite la retouche, jamais l'inverse. Retoucher l'existant (0 crédit) avant de régénérer ; annoncer le coût et le nombre d'essais avant toute dépense.
- Bouche détendue : lèvres à peine séparées, mâchoire relâchée, sans montrer les dents (shotkit.com, creativelive.com). Départ d'une vidéo parlée : expression neutre, bouche fermée ou à peine ouverte (hedra.com).
- Ce qui fait faux : peau trop uniforme, symétrie parfaite (getimg.ai, scientificamerican.com). Pour les lèvres, déduction personnelle : contour trop net. Appliqué dans `outils/studio2/bouche_relachee.py`.
- Couper le silence au début du son (cutout.pro).

### Veille du 2 janvier : première vidéo (animation et accroche)
- Partir d'une image : la consigne décrit surtout le MOUVEMENT, l'image donne déjà l'apparence ; l'écrire comme une chronologie (pixverse.ai, kapwing.com).
- Accroche visuelle ou parlée dans les 1 à 1,5 premières secondes ; une personne immobile face caméra échoue, donc un mouvement dès le début (opus.pro, captions.ai). Blogs de vendeurs : à tester.
- Sous-titres dès la première image, sans trop de texte ; une vidéo courte regardée en entier vaut mieux qu'une longue.
- Clonage vocal : 3 à 10 s de voix peuvent suffire, selon l'expert Assane Gueye ; conseils : mot de passe familial, rappeler soi-même (dakaractu.com, lesoleil.sn). Rien trouvé de propre au Mali : ne pas l'affirmer.
