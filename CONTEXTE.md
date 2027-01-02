# Contexte de reprise — réseaux sociaux Aken (mis à jour le 1er novembre 2026, session 2)

À lire en début de session par Claude avant tout travail réseaux sociaux.

## Règles de l'utilisateur (à appliquer sans redemander)
- Répondre en français, simplement.
- **Marque Aken** : logo et mascotte du site (dépôt `abdelkane-dev/Aken`, dossier `assets`), fond `#0A0A0A`, dégradé orange `#FF3D00 → #FF6B00 → #FFAA00`, titres Montserrat, texte Inter. Style moderne et accrocheur. **Pas de thème malien ou ethnique** (design « bogolan » refusé).
- **Vidéos** : toujours musique accrocheuse + voix off **masculine** + **mascotte qui bouge** (marche, parle, montre, pouce, coucou).
- **Photos** : voix off + musique derrière ; mascotte facultative.
- **Musique** : trouvée en ligne, libre de droits pour usage commercial (Pixabay Music, YouTube Audio Library, Mixkit, Uppbeat), source notée. Un morceau célèbre seulement via le catalogue officiel de la plateforme (Instagram `audioConfiguration` dans Metricool, TikTok `autoAddMusic`). Ne pas composer de musique de A à Z sauf en secours.
- **Voix** : l'utilisateur veut **sa propre voix clonée**. Voix Piper « gilles » jugée trop robotique (secours seulement).
- **Publication** : autorisation générale de publier donnée par l'utilisateur ; montrer le visuel avant si le style change. Prévenir l'utilisateur quand les posts sont prêts pour qu'il fasse LinkedIn en parallèle.
- Rien de fictif présenté comme réel (données de démo marquées « données fictives »).

## Comptes et outils
- **Metricool** (offre gratuite : ~20 posts/mois, pas de LinkedIn) : Facebook, Instagram, TikTok, YouTube, fiche Google. Retrouver le `blogId` avec `getBrandSettings`. Fuseau `Africa/Bamako`. Instagram exige du JPEG. YouTube Short : `youtubeData` (type short, madeForKids false). Fiche Google : `gmbData` type `publication`.
- **Médias** : publiés via les URL brutes de ce dépôt public (`raw.githubusercontent.com/abdelkane-dev/aken-media/main/...`). Google Drive est payant dans Metricool.
- **LinkedIn** : l'utilisateur publie lui-même (programmation native). Skills `linkedin-agent` + `li-human`. Plan de la semaine 1 : `linkedin/semaine-1.md`. Ton : anglais pour ForgeAgent, français pour OrientaML.
- **Nouveaux connecteurs vus en fin de session** (à tester) : vidIQ (`vidiq_voiceover_generate`, `vidiq_generate_music`, tendances), Canva (`remove-background`, `generate-image`), Google Drive (pour récupérer l'enregistrement de voix), OpusClip, Spotify.

## Ce dépôt
- `mascotte/` : 7 poses détourées (PNG transparent) — `coucou`, `pointe`, `pouce`, `marche1`, `marche2`, `bouche-fermee`, `bouche-ouverte`. Mascotte à l'effigie de l'utilisateur ; ne pas modifier son style.
- `outils/animation-mascotte.py` : construit les fonds (slide à 80 % sur fond flou), mixe la voix et génère la bande mascotte (marche, flottement, bouche synchronisée sur le volume de la voix, pop, coucou). Usage : `python3 animation-mascotte.py <dossier> | ffmpeg -f rawvideo -pix_fmt rgba -s 1080x600 -r 30 -i - ...` puis superposition à y=1320, sous-titres en haut (y=110), musique baissée sous la voix (`sidechaincompress`), `loudnorm I=-14`.
- `outils/musique-originale.py` : musique de secours générée (112 BPM). `outils/script-voix-intro.txt` : texte de la vidéo d'intro.
- `2026/10/` : carrousel intro v3 + vidéos publiées. `2026/11/aken-mascotte-demo.mp4` : démo mascotte (voix provisoire), **en attente de l'avis de l'utilisateur**.

## Outils techniques utiles (conteneur neuf)
- `pip install piper-tts rembg onnxruntime` ; voix Piper : `https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-fr-gilles-low.tar.gz` (homme) ou `voice-fr-siwis-medium.tar.gz` (femme).
- Police sous-titres : `/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf`, `drawtext` avec `expansion=none` (sinon « % » casse) ; une phrase trop longue déborde à 52 px : la couper en deux.

## À faire (par ordre)
1. **Réseau** : l'utilisateur doit autoriser dans l'environnement (Network access → Allowed domains) : `pixabay.com`, `cdn.pixabay.com`, `huggingface.co`, `cdn-lfs.huggingface.co`, `cas-bridge.xethub.hf.co`. Vérifier avec `curl -I https://pixabay.com`.
2. **Voix de l'utilisateur** : il enregistre ~1 min au dictaphone (texte fourni dans la conversation : présentation d'Aken, site, boutique Wave/Orange Money, appli, devis WhatsApp) et la dépose dans un dépôt **privé** (`aken-voix` conseillé) ou sur Google Drive. Puis clonage avec Chatterbox multilingue (licence MIT, français) ; sinon proposer ElevenLabs (payant, prix à vérifier) ou tester `vidiq_voiceover_generate`.
3. **Musique** : chercher 2-3 morceaux Pixabay adaptés à chaque vidéo, noter la source.
4. Recueillir l'avis sur la démo mascotte, puis refaire la vidéo d'intro avec sa voix + vraie musique.
5. **Publications quotidiennes** dès lundi 2 novembre dans le quota Metricool ; vérifier d'abord ce qui est déjà programmé (`getScheduledPosts`). Prévenir l'utilisateur pour LinkedIn.
6. Questions encore sans réponse : possède-t-il le domaine `aken.dev` (canonical du site, non rattaché sur Vercel) ? Les témoignages et chiffres du site (5 avis nommés, 5★/12, « +100K membres ») sont-ils réels ?
7. Fiche Google : l'utilisateur remplira les champs plus tard.
8. Côté skills Agensi : l'utilisateur doit envoyer les zips v1.3.1 (dépôt privé `abdelkane-dev/forgeagent-skills`). Le connecteur Agensi est maintenant disponible dans les sessions.

## Session du 1er novembre 2026 (suite)
- **Voix reçue** : enregistrement de l'utilisateur, 2 min 03, m4a AAC 44,1 kHz stéréo, propre, pauses régulières. **Ne jamais la mettre dans ce dépôt public** (dépôt privé `aken-voix` ou Google Drive seulement).
- **Réseau** : `huggingface.co` passe, mais les fichiers de modèles sont bloqués (`cas-server.xethub.hf.co`, `cas-bridge.xethub.hf.co`, `cdn-lfs.huggingface.co`, `cdn-lfs-us-1.hf.co`) → impossible de télécharger Whisper/Chatterbox. `pixabay.com` / `cdn.pixabay.com` répondent 403.
- **vidIQ voix off** = moteur ElevenLabs. Les voix clonées par l'utilisateur dans vidIQ apparaissent en tête de `vidiq_voiceover_list_voices` (`isCustom=true`). Aucune voix perso pour l'instant. Coût : 14 crédits / 1000 caractères. Piste la plus simple pour le clonage.
- **Retour sur la démo mascotte** : « acceptable » mais la mascotte ne marche que dans un sens, mouvements bizarres → à corriger (marche aller-retour avec retournement, transitions entre poses plus douces, gestes variés).

### Réponses de l'utilisateur (1er nov., suite)
- **Voix clonée sur ElevenLabs** (compte de l'utilisateur, pas via vidIQ). `api.elevenlabs.io` est bloqué par le réseau ; l'ajout de domaines est refusé de son côté. **Méthode retenue** : Claude écrit le texte → l'utilisateur le génère dans ElevenLabs avec sa voix → il dépose le MP3 dans un dossier Google Drive « Aken voix off » → Claude le récupère avec le connecteur Google Drive. Autre piste : connecter le connecteur ElevenLabs sur claude.ai (orienté agents vocaux, synthèse vocale non confirmée).
- **« Posts publicitaires »** = les posts normaux programmés avec Metricool (pas de pubs payantes).
- **Mascotte** : plus de contour blanc d'autocollant (script `outils/detourage-mascotte.py`). Il veut un **avatar façon 3D** qui bouge (pas forcément comme un humain). Démo gratuite façon 2,5D : `outils/avatar-mascotte.py` (respiration, balancement, bouche sur la voix, coucou de fin). Vraie 3D possible avec `vidiq_generate_video` (image vers vidéo), mais vidIQ n'a que **140 crédits** (recharge le 1er déc.) et le prix est seulement annoncé à l'envoi. Figma Weave demande d'abord de lier son compte Figma sur app.weavy.ai.
- **Musique** : Spotify sert à écouter, pas à télécharger, et ses morceaux ne sont pas libres de droits → interdit. Le Chromium du conteneur passe par le même réseau (Pixabay, Mixkit, Uppbeat bloqués). Options : `vidiq_generate_music` (libre de droits, 25 crédits), musique officielle Instagram/TikTok via Metricool, ou musique de secours générée.
- **Connecteurs utiles** : Metricool (programmer/analyser), vidIQ (voix, musique, vidéo IA, tendances), Canva (visuels, détourage), Google Drive (récupérer les voix), OpusClip (montage/sous-titres d'une vidéo), Figma/Gamma (visuels/présentations), Gmail. Apollo, Vercel, Miro, Sheets : hors réseaux sociaux.

### Avatar 3D (1er nov., suite) — démo 2,5D refusée (« pixelise, pas dynamique »)
- L'utilisateur veut un **vrai avatar 3D** cartoon (style film d'animation) qui bouge, parle avec sa voix et resserve pour toutes les vidéos. Cahier des charges complet : squelette, visage expressif, bibliothèque d'animations, studio Three.js, export vidéo sur fond transparent.
- **Connecteur ElevenLabs maintenant connecté** (outils `creative_*`). Voix clonées « Abdoul » (fr, accent africain) : `wVCurQkwZwgv2ptFiiKd`, `8ajUriO8xBZ8dUwW9ayY`, `3CKoXvrhTt2xBTcO2hcc` → demander laquelle garder. Modèles dispo : images (Nano Banana Pro, GPT Image…), vidéo (OmniHuman 1.5 = image + voix → avatar qui parle, Kling 3, Seedance, Veo), détourage vidéo, musique (`eleven_music_v2_5`), bruitages.
- Flux ElevenLabs « Aken – Avatar 3D mascotte » : `77C3kTKJRZ4P42SnPtpI` (références coucou + face déjà posées).
- Estimations (rien n'a été lancé) : rendu 3D ×2 ≈ 4 870 crédits (~0,97 $) ; voix 15 s ≈ 212 ; avatar parlant OmniHuman ≈ 13 900 (~2,78 $) ; clip Kling 3 Pro 5 s ≈ 5 090 (~1,02 $).
- **Limite honnête** : aucun outil accessible ici ne fabrique de modèle 3D riggé (GLB). Meshy/Tripo/Mixamo/Blender sont bloqués par le réseau. Piste GLB : planche de référence générée ici → l'utilisateur la passe dans Meshy ou Tripo (image vers 3D) puis Mixamo (squelette + animations) → Claude construit le studio Three.js. Visage complet (sourire, lèvres) = blendshapes à faire par un graphiste 3D ou Character Creator.
- **Rendus 3D faits** (Nano Banana Pro, 4 872 crédits) : rendu A (sourire bouche fermée, **retenu**) et rendu B (dents visibles), dans le flux ElevenLabs. Format sorti en 16:9 (1376×768) malgré la demande 9:16 → régler `aspect_ratio` sur le nœud la prochaine fois. Attente : choix A ou B, et l'utilisateur supprime 2 des 3 voix « Abdoul » dans ElevenLabs avant la voix d'essai.

### Stockage (règle du 1er nov.) — **plus aucun média sur GitHub**
- L'utilisateur ne veut plus de fichiers stockés sur son GitHub. Ce dépôt ne garde que ce `CONTEXTE.md` et les scripts. Médias → **Google Drive**, dossier « Aken – Réseaux sociaux » (`1MWCOU4YZjAct4Nhs1nB2klHA0ZgrTVby`) : sous-dossiers « Mascotte 3D » (`1hjRWJ3IZCUehG0R31sVCpilXHjs7Bfnp`), « Voix off » (`1ec2odRdMFfks8OjOe9O6GR4DJoq_TfIR`), « Vidéos » (`1z-Imy6oRrQpP2lWSG-nfLzmypdHIn6Qu`).
- Limite : le connecteur Drive n'envoie un fichier qu'en base64 dans l'appel → OK pour petits fichiers, pas pour des vidéos de plusieurs Mo. Les originaux restent dans le flux ElevenLabs (liens signés valables 2 h, utilisables pour Metricool au moment de programmer).
- Voix retenue : **`wVCurQkwZwgv2ptFiiKd`** (identique à l'extrait envoyé par l'utilisateur). Voix d'essai 12,3 s faite (212 crédits). Avatar parlant OmniHuman lancé (11 945 crédits), à partir du rendu A recadré en vertical.
- **Avatar parlant v1 fait** (OmniHuman 1.5, 11 945 crédits) : 12,5 s, 1088×1920, 25 i/s, avec ta voix. Lèvres synchronisées, gestes (mains ouvertes, pouces, doigt levé), clignements. Petites taches claires possibles en haut de l'image → recadrer légèrement au montage. Génération `YhZtFQipmBwRrw4hAHbR` dans le flux ElevenLabs. Total dépensé ce jour ≈ 17 030 crédits ElevenLabs.
- Recette réutilisable pour chaque vidéo : texte → `creative_generate_speech` (voix `wVCurQkwZwgv2ptFiiKd`, eleven_v4) → OmniHuman avec le nœud image `StUWt8aXk9TdVw6XJrRX` (rendu A vertical) → montage (fond Aken, sous-titres, musique) → publication.

## Programmation Metricool faite le 1er nov. 2026 (heure de Bamako)
Règle de l'utilisateur : **une vidéo tous les 3-4 jours**, et entre deux vidéos des **posts photo** (images fixes + voix off + musique). Chaque post différent, jamais répétitif.
Réseaux de chaque post : Facebook Reel + Instagram Reel + TikTok + YouTube Short (déclarés « contenu IA »).

| Date | Heure | Type | Sujet |
|---|---|---|---|
| dim. 1 nov. | 18:00 | Vidéo avatar | « Salut, moi c'est Abdoul » (présentation) |
| lun. 2 | 10:00 | Photo | Astuce : crée ta fiche Google |
| mar. 3 | 18:00 | Photo | Un site vitrine, c'est quoi ? (75 000 FCFA) |
| mer. 4 | 10:00 | Vidéo avatar | Tu vends encore tout sur WhatsApp ? |
| jeu. 5 | 10:00 | Photo | 3 réflexes sécurité (audit Aken) |
| ven. 6 | 12:00 | Photo | Une appli mobile, c'est pour qui ? |
| sam. 7 | 10:00 | Photo | 3 réglages WhatsApp Business |
| dim. 8 | 18:00 | Vidéo animée | 3 signes que ton business perd des clients |
| mer. 11 | 10:00 | Vidéo animée | Combien coûte un site au Mali ? |
| dim. 15 | 18:00 | Vidéo animée | Payer avec Wave / Orange Money |
| mer. 18 | 10:00 | Vidéo animée | Avant/après : cahier → logiciel (données fictives) |
| dim. 22 | 18:00 | Vidéo animée | 3 idées reçues |
| mer. 25 | 10:00 | Vidéo animée | C'est quoi ton business ? (-10 %) |

**À faire ensuite** : posts photo des 9-10, 12-14, 16-17, 19-21, 23-24, 26-30 nov. (nouveaux sujets, voix + musique). Quota Metricool gratuit (~20 posts/mois) : 13 posts déjà en novembre → vérifier la limite avant d'en ajouter.

### Outils de production (dans `outils/studio/`, médias ignorés par git)
- `engine.css/js` + `render.js` : moteur d'animation image par image (Playwright → ffmpeg). `build.py` : voix + sous-titres karaoké calés sur la voix (`align.py`) + musique baissée sous la voix + carton de fin WhatsApp. `specs.py` (vidéos), `photos.py` (posts photo, mode `photo=True` = images fixes avec léger zoom, sans sous-titres).
- Polices Montserrat (npm `@fontsource/montserrat`) et `logo.png` (dépôt `abdelkane-dev/aken`, `assets/logo.png`) à recopier dans `outils/studio/` sur un conteneur neuf.
- **Hébergement pour Metricool** : branche temporaire `tmp-medias` du dépôt → Metricool copie le fichier sur son serveur → branche vidée juste après (accord de l'utilisateur le 1er nov.). Le proxy ne peut pas supprimer la branche : l'utilisateur peut la supprimer sur GitHub.
- **Musiques** : 3 morceaux générés par vidIQ (IA, libres de droits) : `amapiano`, `afrohouse`, `lofi` (60 s). vidIQ : 65 crédits restants (recharge le 1er déc.).
- **ElevenLabs** : forfait 40 000 crédits/mois, **il en reste environ 6 600** → plus d'avatar parlant possible ce mois-ci (≈ 12 000 crédits chacun). Une voix off ≈ 250-400 crédits. L'avatar du 8 nov. a été remplacé par une vidéo animée.
- Analyse concurrents (vidIQ, Afrique de l'Ouest francophone) : ce qui marche = face caméra + accroche forte en 3 s, prix affichés, astuces pratiques (ex. « Wave sans connexion » 609 k vues), sous-titres dynamiques, voix + musique.

### Liberté de diffusion (règle donnée le 1er nov.)
- Claude choisit librement la fréquence et la répartition : une seule vidéo partout, une vidéo + des images, ou vidéos seulement sur TikTok/YouTube et photos ailleurs. Varier.
- Un même contenu peut être publié le même jour sur plusieurs réseaux (même vidéo ou même photo voix + musique).
- **TikTok et YouTube : priorité aux vidéos**, même si ce sont les mêmes que sur les autres réseaux.
- Éviter de republier exactement la même vidéo **sur le même réseau** (TikTok/Instagram baissent la portée des doublons).

### Reste à faire côté utilisateur
- Supprimer la branche vide `tmp-medias` sur GitHub ; supprimer les 2 voix « Abdoul » en trop dans ElevenLabs.
- Répondre aux commentaires (ou les transmettre à Claude pour préparer les réponses) ; LinkedIn en parallèle.
- Réponses (1er nov.) : l'utilisateur **ne possède pas** `aken.dev` ; les avis, notes et chiffres du site sont **faux** → il va les remplacer. **Ne jamais citer ces avis/chiffres dans les posts.** La fiche Google est remplie : publier dessus aussi.
- Prochaine session Claude : bilan des statistiques de la 1re semaine (Metricool), puis posts photo du 9 au 30 nov. dans le quota restant.

### Mise à jour du 1er nov. (suite)
- **Fiche Google ajoutée** à tous les posts programmés (`gmbData.type = photo` : la vidéo du jour va dans la galerie), + 2 actualités texte (`publication`) le mar. 3 à 12 h et le ven. 6 à 10 h. Utiliser tous les réseaux connectés à Metricool (Facebook, Instagram, TikTok, YouTube, Google).
- Rappel de la règle : **une seule vidéo tous les 3-4 jours**, publiée le même jour sur tous les réseaux ; les autres jours, une publication photo (voix + musique) sur tous les réseaux ; on peut ajouter des photos un jour de vidéo.
- **Commentaires** : l'utilisateur autorise Claude à y répondre. YouTube via vidIQ (`vidiq_video_comments` / `vidiq_reply_to_comment`) ; Instagram, Facebook et TikTok ne sont pas accessibles par les outils. Autorisation YouTube donnée par l'utilisateur le 1er nov. : les réponses passent maintenant directement.
- **Commentaire traité (réponse publiée le 1er nov.)** : « Intéressant mais pas de son 😢❤ » (@AïssaTouré-n7y) sur le Short du 31 oct. (`fZv2SSuq2aI`, commentId `UgyrZc64amJphpZ9x_14AaABAg`). Vérifié : cette vidéo est **réellement muette** (fichier `aken-intro-short.mp4`, -91 dB). Réponse prévue : « Merci beaucoup ❤️ Tu as raison, cette version est partie sans le son, désolé 🙏 Une nouvelle vidéo, avec la voix cette fois, arrive ce soir à 18 h sur la chaîne. Et si tu as une question sur ton projet : WhatsApp +223 93 78 99 16 » (à adapter si publiée après le 1er nov. au soir). Toutes les vidéos de novembre ont bien du son (≈ -17 dB).

### Routine quotidienne automatique (demandée le 1er nov.)
L'utilisateur veut une gestion **automatique chaque jour, sans attendre son accord** : vérifier les publications, répondre aux commentaires, analyser les statistiques et les concurrents, compléter le calendrier.
- Une Routine se déclenche chaque jour à **19 h 47 (Bamako)** dans cette même session.
- Musiques vidIQ (liens permanents, à retélécharger sur un conteneur neuf) :
  - amapiano : https://ai-music-tracks.s3.us-east-1.amazonaws.com/019dfbf5-5e17-454f-9317-d8e5a2c09061/f5705de8-eb61-439d-ab2b-8ae5aa4bb8c3.wav
  - afrohouse : https://ai-music-tracks.s3.us-east-1.amazonaws.com/019dfbf5-5e17-454f-9317-d8e5a2c09061/76272922-6e17-4ea9-9e83-798fc26517dd.wav
  - lofi : https://ai-music-tracks.s3.us-east-1.amazonaws.com/019dfbf5-5e17-454f-9317-d8e5a2c09061/5fd99dad-fba3-4b18-9237-7f1025c1c9fd.wav
- Garde-fous : jamais de suppression de posts publiés, jamais de pub payante, jamais de message privé ; aucun avis ni chiffre inventé ; ElevenLabs : garder au moins 2 000 crédits de réserve ; vidIQ : 10 crédits par jour au maximum (65 restants jusqu'au 1er déc.) ; vérifier le quota Metricool avant d'ajouter un post. Commentaire sensible (plainte, insulte, question juridique ou de prix non connu) → réponse polie qui renvoie vers le WhatsApp, et le signaler dans le journal.
- Limites des outils : réponses aux commentaires **YouTube seulement** (vidIQ) ; pas de « j'aime », pas d'accès aux commentaires Instagram, Facebook ou TikTok ; concurrents via vidIQ (recherche de vidéos qui cartonnent) et Metricool (concurrents à ajouter dans Metricool par l'utilisateur).

### Fiche Google (guide donné le 1er nov.)
- Site officiel stable à utiliser partout : **https://aken-two.vercel.app** (domaine de production Vercel). L'adresse en `aken-ihf1sayge-…vercel.app` enregistrée dans Metricool est une adresse de prévisualisation → à remplacer.
- Catégorie principale conseillée « Concepteur de sites Web », zone desservie Bamako, adresse masquée, téléphone/WhatsApp +223 93 78 99 16. Logo carré + couverture 1600×900 (rendu 3D A) envoyés à l'utilisateur.

### Stratégie v2 (8 nov. 2026) — adaptée de la vidéo « Agent Reach » et des chiffres réels
Méthode retenue (celle de la vidéo) : comparer **son compte vs les concurrents** (vues, sujets, accroches) puis décider quoi publier.
- **Chiffres réels du 1er au 7 nov.** (Metricool). Les 7 posts sont partis sur Facebook, Instagram, TikTok, YouTube et Google.
  - Facebook Reels (vues) : « Un site vitrine, c'est quoi ? » **268**, intro avatar 91, astuce fiche Google 62, appli mobile 45, sécurité 19, vendre sur WhatsApp 13, WhatsApp Business 6. **Temps moyen regardé : 1 à 3 s** (sauf 12 s pour « Tu vends encore tout sur WhatsApp ? ») → l'accroche n'arrête pas le pouce.
  - Instagram Reels (vues) : 34 / 15 / 13 / 4 / 4 / 3 / 2 / 2 ; temps moyen 4 à 13 s ; 0 à 3 « j'aime », 3 commentaires en tout.
  - TikTok, YouTube : **aucune donnée via Metricool** (compte TikTok perso, YouTube vide) → demander à l'utilisateur une capture de ses stats TikTok, ou 1 appel vidIQ (5 crédits).
  - Google : 0 vue (fiche pas encore validée). YouTube : aucun nouveau commentaire.
  - Échantillon minuscule (7 posts, < 300 vues) : tendances, pas certitudes.
- **Ce que font les concurrents qui cartonnent** (vidIQ, 1er nov.) : une vraie personne face caméra, une question dès les 3 premières secondes, prix et réponses concrètes (« combien coûte l'envoi », 44× la médiane), astuces pratiques locales (« Wave sans connexion », 609 k vues), portraits d'entrepreneurs.
- **Règles v2 pour tout nouveau post** :
  1. Accroche dans la **première seconde** : question déjà à l'écran à l'image 1 (pas de fondu), voix dès 0 s, vidéo de 10 à 15 s.
  2. Ratio **3 astuces utiles pour 1 offre**. Sujets concrets (prix, photos produit, erreurs courantes), jamais d'avis ni de chiffre inventé.
  3. **Un seul mot-clé d'appel** : « Écris SITE sur WhatsApp » + lien `https://wa.me/22393789916?text=SITE` dans la légende (cliquable sur Facebook, YouTube, Google) → on compte les messages « SITE » pour mesurer.
  4. Questions simples à répondre en commentaire (oui/non, 1-2-3, « écris ta phrase »), pas « tag un ami ».
  5. Montrer du **vrai travail** : captures ou enregistrements d'écran de vrais projets d'Aken. À demander à l'utilisateur 2-3 projets réels qu'il accepte de montrer.
  6. Moins de posts, meilleurs : quota gratuit Metricool limité ; TikTok et YouTube en priorité (vidéos), Facebook ensuite, Instagram après avoir gagné des abonnés.
- **Rappel** : le numéro WhatsApp officiel est +223 93 78 99 16. De vieux commentaires YouTube (2025) donnaient `wa.me/22366378213` : à faire confirmer par l'utilisateur.

### Limites découvertes le 8 nov. (à lire avant de promettre de l'automatique)
- **La routine « 19 h 47 » ne s'exécute pas toute seule.** Elle envoie un rappel dans cette session ; les rappels du 1er au 7 nov. ne sont arrivés que le 7 nov. au soir, d'un coup. Rien n'a été fait automatiquement entre-temps (les posts, eux, sont partis car programmés dans Metricool).
- Une routine créée par l'outil de cette session démarre **sans le dépôt et sans les connecteurs** (Metricool, vidIQ, ElevenLabs, Drive, Vercel) : test réel fait le 8 nov. (session `cse_01Cd7Z1YJaugFkezNVv3JarW`, seuls ffmpeg et git étaient disponibles). Inutilisable telle quelle. Pour une vraie automatisation, l'utilisateur doit créer la routine dans l'interface Routines de claude.ai en y attachant les connecteurs.
- **ElevenLabs héberge maintenant les voix sur `elevenlabsusercontent.com`.** L'utilisateur a d'abord refusé par erreur, puis **autorisé ce site le 8 nov.** (ajouté à l'environnement Default) : les voix se téléchargent à nouveau.
- **Calendrier** (8 nov.) : posts v2 programmés le **9 nov. 10 h** (3 erreurs d'une page Facebook), **10 nov. 18 h** (écris ton offre en une phrase), **12 nov. 10 h** (photos produit au téléphone), sur Facebook, Instagram, TikTok, YouTube, Google. Vidéos déjà prévues : 8 (18 h), 11, 15, 18, 22, 25. **Reste vide : 13, 14 nov.** puis 16-17, 19-21, 23-24, 26-30 (quota gratuit Metricool à surveiller). Mesure : compter les messages WhatsApp qui commencent par « SITE ».
- **Agent Reach** (`Panniantong/Agent-Reach`, MIT, ~110 k étoiles) : outil local en lecture seule (recherche/lecture de X, Reddit, YouTube, GitHub, LinkedIn emplois…), ne publie rien. LinkedIn = uniquement offres d'emploi (chercher/lire). Instagram, Facebook, X = « expérimental », via les cookies du compte principal de l'utilisateur et un navigateur furtif (CloakBrowser) → risque de blocage du compte ; le README conseille un compte secondaire. Non installé ; ne le ferait que sur accord, après lecture des scripts.
- **LinkedIn gratuit et officiel** : programmation native LinkedIn (illimitée) ou Typefully (offre gratuite ~10 posts/mois selon sa page de prix ; vérifier à l'inscription). Metricool gratuit n'inclut pas LinkedIn.

### Mises à jour du 8 nov. (soir) : réponses de l'utilisateur et site akendev.com
- **Numéro officiel confirmé : +223 93 78 99 16.** L'autre (66 37 82 13) est pour une autre activité : ne jamais l'utiliser.
- **Nouveau site : https://akendev.com** (remplace aken-two.vercel.app et l'ancienne adresse de prévisualisation). Cartes de visite mises à jour (`akendev.com`). À changer par l'utilisateur : champ « Site Web » de la fiche Google et du compte Metricool.
- **Voix ElevenLabs** : les 3 voix « Abdoul » étaient les mêmes (créées 3 fois). On garde `wVCurQkwZwgv2ptFiiKd`.
- **Projets : l'utilisateur autorise à parler de tous ses projets publics ; pour les privés, seulement le nom.**
  - Publics (GitHub abdelkane-dev) : `forgeagent` (agents IA Claude, Apache 2.0), `Hotel-management-django` (gestion hôtelière Django : réservations, clients, chambres, personnel, facturation, rôles), `Mes_delice` (gestion de pâtisserie Django : clients commandent et suivent, admin gère produits, stock avec alertes, commandes), `Transport` (**projet académique** de réservation de billets de bus, Django 5 + DRF), `taskflow` (pas de README), `Initiation_git_devops` (projet de cours), `aken-media` (ce dépôt).
  - **Règle de confidentialité (consigne de l'utilisateur) : ne parler publiquement que des dépôts publics, d'OrientaML (en ligne) et des services d'akendev.com. Ne jamais nommer ni détailler d'autres projets privés ; aucun post sur eux. En cas de doute, rester générique.**
  - Ne présenter que des faits tirés des README ; **Transport est académique**, ne pas le présenter comme un projet client.
- **Contenu de akendev.com utilisable** (prix : site vitrine 75 000 FCFA, boutique en ligne 140 000, application mobile 220 000, -10 % 1er projet, acompte 30 %, 30 jours de suivi, hébergement 1 an offert pour le site vitrine ; délais : vitrine 1 à 2 semaines, projet complet 4 à 8 semaines ; paiements Wave, Orange Money, Moov Money, cartes).
- **À NE PAS citer tant que l'utilisateur ne les a pas confirmés** (encore affichés sur akendev.com) : « Avis vérifiés 5.0 » et les 3 témoignages, « +100K membres », « 12 projets réalisés », compteurs « utilisateurs / 0 % satisfaction », résultats chiffrés des études de cas (« 3 h gagnées par jour », « zéro double-réservation », « zéro incident », « des centaines d'utilisateurs »). Il avait dit que les avis et chiffres étaient faux et qu'il les remplacerait.
- **Problèmes du site à signaler à l'utilisateur** : certains liens « Voir le code » pointent vers des dépôts privés (erreur 404) ou un mauvais nom de dépôt ; une étude de cas nomme un projet que l'utilisateur veut garder confidentiel ; zone « Intégrez ici votre widget Cal.com » encore visible ; adresse e-mail `akenkdev@gmail.com`.
- **Posts programmés en plus** (format v2, 5 destinations) : 9 nov. 10 h erreurs d'une page Facebook ; 10 nov. 18 h offre en une phrase ; 12 nov. 10 h photos produit ; **13 nov. 18 h gestion hôtelière (Hotel-management-django)** ; **14 nov. 10 h gestion de pâtisserie (Mes_delice)**. Idées à suivre : Transport (projet académique, à présenter comme tel), ForgeAgent (public), Mes projets privés par leur nom seulement.
- **Reste vide** : 15 nov. (vidéo déjà prévue à 18 h), 16-17, 19-21, 23-24, 26-30 nov.

### Instructions de l'utilisateur du 8 nov. (fin d'après-midi) : projets et services
- **Tous les projets privés peuvent être utilisés** (pas seulement leur nom). Ne pas utiliser les avis/chiffres du site. **Utiliser les services et projets de akendev.com** (page d'accueil) : sites vitrines, boutiques en ligne, applications mobiles, outils de gestion et automatisation, bases de données et tableaux de bord, cybersécurité (audit, protection), formation, marketing digital, systèmes de réservation, plateformes e-learning.
- **Projets « académiques » : ne pas écrire « académique »**, les présenter comme des projets réels. **Limite que je garde** : ne jamais inventer de client, de lieu, de chiffre ni de résultat (ex. `Transport` : « j'ai conçu le backend », sans client). L'utilisateur est l'auteur de ces dépôts.
- **README privés lus le 8 nov.** :
  - `ORIANTAML` (OrientaML) : Django 5.2, ML scikit-learn (ensemble), chatbot OrianIA (Groq/Llama 3 + RAG), analyseur de CV, notifications WebSocket, PWA, abonnements 2 500 / 5 000 / 10 000 FCFA par mois, paiements Orange Money / Moov / Wave prévus ; **en ligne : https://oriantaml.onrender.com**.
  - `devlink` : une ligne (« plateforme panafricaine pour développeurs : apprendre, collaborer, partager, trouver des opportunités »).
- **Posts programmés le 8 nov. (format v2/v3, 5 destinations)** : 9 nov. 10 h erreurs d'une page Facebook ; 10 nov. 18 h offre en une phrase ; 12 nov. 10 h photos produit ; 13 nov. 18 h gestion hôtelière ; 14 nov. 10 h gestion de pâtisserie ; **16 nov. 10 h base de données centrale (remplace les fichiers Excel)** ; **17 nov. 18 h protéger son contenu numérique (générique)** ; **19 nov. 10 h OrientaML** ; **20 nov. 12 h réservation de billets de bus**. Vidéos déjà prévues : 11, 15, 18, 22, 25 nov.
- **Idées suivantes (déjà validées par l'utilisateur)** : audit de sécurité (double authentification, pare-feu, sauvegardes testées, formation de l'équipe), conception offline-first (3G), système de réservation (hôtels, cliniques, salons), plateforme e-learning, automatisation de gestion, ForgeAgent (public), DevLink.
- **Quota Metricool** : 24 publications en novembre (hors posts GMB texte) acceptées sans erreur ; surveiller.
- **Crédits ElevenLabs** (estimation) : ≈ 4 200 restants au 8 nov. soir (réserve minimale 2 000).

## Journal des routines


### 8 nov. (nuit) : purge des projets sensibles
- Post du 17 nov. 18 h remplacé par une vidéo générique « 3 astuces pour protéger un magazine numérique » (Metricool id 420882600, uuid 385825624765319587), sans nom de projet. Spec `v3-contenu` dans `outils/studio/photos.py`.
- Noms et détails des deux projets sensibles retirés du contexte et du code (historique de la branche réécrit en local ; envoi forcé en attente de l'accord de l'utilisateur).

### 8 nov. (nuit) : calendrier complété (posts génériques, aucun nom de projet sensible)
- 21 nov. 10 h sécurité (3 gestes) ; 24 nov. 18 h appli qui marche en 3G ; 27 nov. 10 h système de réservation ; 29 nov. 18 h plateforme e-learning. 5 destinations chacun. Specs `v3-securite`, `v3-offline`, `v3-reservation`, `v3-elearning` dans `outils/studio/photos.py`.
- Jours encore vides : 23 nov., 26 nov., 28 nov., 30 nov. (volontairement, pour ne pas surcharger).
- Crédits ElevenLabs (estimation) : ≈ 2 650 restants (réserve minimale 2 000) → pas de nouvelle voix payante pour l'instant.

### Routine du 9 nov. (soir)
- Metricool : posts du 8 nov. (18 h) et du 9 nov. (10 h) publiés sur les 5 destinations, sans échec. Prévus : 10, 11, 12, 13 nov., puis 14-29 nov. (le calendrier couvre déjà plus de 3 jours).
- Commentaires YouTube : aucun commentaire sans réponse du propriétaire (3 fils récents, tous déjà traités). Aucune réponse publiée.
- Stats détaillées et recherche de concurrents non lancées aujourd'hui (rien de nouveau à publier ; crédits vidIQ économisés). Aucun nouveau post créé, crédits ElevenLabs inchangés (≈ 2 650).
- Une notification de la routine du 8 nov. était arrivée en retard (la routine ne tourne que si la session est éveillée).

### Routine du 14 nov. (soir, rattrapage des 10 à 14 nov.)
- Les notifications des 10, 11, 12, 13 et 14 nov. sont arrivées groupées (la session était endormie) ; une seule routine a été faite pour la période.
- Metricool : tous les posts du 10 au 14 nov. publiés sur les 5 destinations, aucun échec. Prévus ensuite : 15, 16, 17, 18, 19, 20, 21, 22, 24, 25, 27, 29 nov. (calendrier couvert au-delà de 3 jours).
- Commentaires YouTube : aucun nouveau commentaire, rien sans réponse. Aucune réponse publiée.
- Statistiques détaillées et concurrents non lancés (crédits vidIQ économisés). Aucun nouveau post, crédits ElevenLabs inchangés (≈ 2 650).

### Routine du 15 nov. (soir)
- Metricool : post du 15 nov. 18 h (Wave / boutique) publié sur les 5 destinations. Prévus : 16, 17, 18, 19, 20, 21, 22, 24, 25, 27, 29 nov.
- YouTube : aucun commentaire sans réponse. À signaler à l'utilisateur : le commentaire épinglé de la nouvelle vidéo DevLink (publié le 15 nov. par la chaîne) contient encore le texte « [LIEN DE DÉMONSTRATION] » à remplacer. Rien publié par la routine. DevLink est un projet privé : pas de post Aken dessus sans accord.
- Pas de nouveau post, crédits ElevenLabs inchangés (≈ 2 650).

### Routine du 16 nov. (soir)
- Metricool : post du 16 nov. 10 h (base de données centrale) publié sur les 5 destinations. Prévus : 17, 18, 19, 20, 21, 22, 24, 25, 27, 29 nov.
- YouTube : aucun commentaire de visiteur sans réponse. Le commentaire épinglé de la vidéo DevLink contient toujours « [LIEN DE DÉMONSTRATION] » (déjà signalé à l'utilisateur).
- Pas de nouveau post, crédits ElevenLabs inchangés (≈ 2 650).

### Routine du 17 nov. (soir)
- Metricool : post du 17 nov. 18 h (« protéger un contenu numérique », générique) publié sur les 5 destinations. Prévus : 18, 19, 20, 21, 22, 24, 25, 27, 29 nov.
- YouTube : aucun commentaire de visiteur sans réponse ; le commentaire épinglé DevLink contient encore « [LIEN DE DÉMONSTRATION] » (déjà signalé).
- Pas de nouveau post, crédits ElevenLabs inchangés (≈ 2 650).

### Routine du 21 nov. (soir, rattrapage des 18 à 21 nov.)
- **Problème : « You have reached your Metricool account limit. »** Les posts du 19 nov. (OrientaML), 20 nov. (réservation de bus) et 21 nov. (sécurité) sont en ERREUR sur les 5 destinations (non publiés). Le post du 18 nov. a été publié normalement. Les posts du 22, 24, 25, 27 et 29 nov. sont encore « Pending » et vont très probablement échouer pour la même raison.
- Cause probable : quota mensuel de publications du forfait gratuit Metricool atteint. Rien n'a été reprogrammé (la limite bloquerait aussi une reprogrammation en novembre). Options : attendre le début de décembre pour reprogrammer les posts échoués, ou voir le forfait dans Metricool.
- YouTube : aucun commentaire de visiteur sans réponse ; le commentaire épinglé DevLink contient toujours « [LIEN DE DÉMONSTRATION] ».
- Pas de nouveau post, crédits ElevenLabs inchangés (≈ 2 650).

### Routine du 22 nov. (soir)
- Le post du 22 nov. (idées reçues) est aussi en ERREUR (limite Metricool). Échecs à reprogrammer en décembre : 19 nov. OrientaML (id 420875770), 20 nov. bus (420875812), 21 nov. sécurité (420893717), 22 nov. idées reçues (412715954). En attente et à risque : 24 (420893826), 25 (412715987), 27 (420893856), 29 nov. (420893881).
- Plan annoncé à l'utilisateur : reprogrammer en décembre, en espaçant, sauf avis contraire. Aucune réponse de l'utilisateur à ce jour. Pas d'autre action (aucun commentaire YouTube de visiteur à traiter).

### 4 déc. : retour de l'utilisateur (nouveau style vidéo + outils gratuits)
- L'utilisateur constate l'absence de posts depuis la fin novembre (limite mensuelle Metricool) et trouve les vidéos Aken « toutes pareilles, trop basiques ». Il envoie une vidéo modèle : un personnage détouré assis dans un fauteuil sur fond uni, avec de gros mots animés qui apparaissent devant/derrière lui (texte rouge/vert/noir), des cartes de logos (barrées pour les outils payants), musique/voix, 24 s, format vertical.
- Outils cités dans la vidéo (alternatives gratuites/open source aux outils payants) : Open Generative AI (Anil-matcha, MIT), Voice Studio (debpalash/VoiceStudio, AGPL, cloneur de voix local), AppFlowy (↔ Notion), OpenWhispr (↔ Wispr Flow, MIT), OpenProject (↔ Asana), Cal.diy / Cal.com (↔ Calendly), Chatwoot (↔ Intercom/Zendesk), Cap (↔ Loom). Demande : les installer et les utiliser à la place des outils payants.
- Test : OrientaML reprogrammé le 4 déc. à 18 h (id 454015749) pour vérifier que le quota Metricool de décembre accepte les publications. Autres posts en erreur de novembre : 20 (420875812), 21 (420893717), 22 (412715954), 24 (420893826), 25 (412715987), 27 (420893856), 29 nov. (420893881) → à reprogrammer si le test passe.
- Les fichiers locaux (mascotte, polices, voix, musiques, vidéos du dossier `brouillons/`) ont disparu avec le conteneur ; il faut les renvoyer ou les refaire (la mascotte détourée surtout).


### 4 déc. : NOUVELLES RÈGLES (priment sur les anciennes)
- **Numéro WhatsApp officiel : +223 66 37 82 13** (WhatsApp Business, un agent IA répond aux gens). Lien : `https://wa.me/22366378213?text=SITE`. L'ancien numéro 93 78 99 16 n'est plus à utiliser dans les nouvelles vidéos et légendes.
- **Ne plus jamais parler de prix** (sites, boutiques, apps…) dans les vidéos ni les légendes.
- **Les anciens posts (ancien numéro ou prix) : on les laisse tels quels**, on ne les modifie pas ; seules les nouvelles créations suivent les nouvelles règles.
- **Style vidéo : varier les formats** (pas seulement texte sur fond sombre). Recherche faite le 4 déc. sur les vidéos « influenceurs IA / UGC » : accroche en 0-3 s, problème, solution, appel à l'action doux ; sous-titres gros et incrustés ; 90 % d'images/écrans/b-roll et le personnage par bouffées ; rythme rapide ; voix naturelle ; étiquette « contenu IA » obligatoire (déjà cochée dans Metricool).
- Nouveaux formats construits dans `outils/studio2/` (HTML → vidéo, `python3 build_chat.py <nom>`) : « faux chat WhatsApp » (`chat-site`), « mots qui claquent » avec la mascotte en sticker (`kin-google`). Mascotte détourée depuis la vidéo d'intro du 1er nov. (`cutout.py`) ; photo de l'utilisateur utilisée comme avatar du chat (non versionnée).
- Posts programmés le 4 déc. : chat-site 12 h 55 (id 454052201), kin-google 18 h (id 454052305). OrientaML (ancien numéro) devait partir à 12 h 35. Autres posts reprogrammés (ancien numéro, laissés tels quels) : 6 déc. bus, 8 déc. sécurité, 10 déc. idées reçues, 12 déc. 3G, 14 déc. réservation, 16 déc. e-learning.
- Quota Metricool : se réinitialise chaque mois (confirmé par l'utilisateur).
- Outils open source cités dans la vidéo modèle de l'utilisateur (pour son PC, sans carte graphique, Intel Iris Xe) : OpenWhispr, Cap, Voicebox/VoiceStudio, AppFlowy, OpenProject, Cal.com, Chatwoot, Open Generative AI. Rien d'installé ici (pas de GPU, réseau limité). L'accès à `static.metricool.com` a été ajouté à l'environnement pour récupérer la mascotte.
- Connecteur ElevenLabs : demande de reconnexion avec plus de droits (utilisation du compte non lisible) ; pas de voix off dans les deux nouvelles vidéos (musique originale + bruitages).

### Rattrapage du 13-14 déc. (la session a été relancée plusieurs fois, routines groupées)
- Metricool : posts anciens publiés normalement (8 déc. sécurité, 10 déc. idées reçues, 12 déc. 3G). Restent à partir : 14 déc. 18 h réservation, 16 déc. 10 h e-learning (anciennes vidéos, ancien numéro, laissées telles quelles).
- Nouveaux posts (numéro 66 37 82 13, aucun prix, étiquette IA) : 15 déc. 10 h `kin-whatsapp` (id 467942625) ; 18 déc. 10 h `chat-resto` (id 467943774). Déjà publiés le 4 déc. : `chat-site`, `kin-google`.
- Le post `kin-whatsapp` prévu le 5 déc. n'avait jamais été programmé (session interrompue) : corrigé.
- Commentaires YouTube : aucun commentaire de visiteur sans réponse. Le commentaire épinglé DevLink contient toujours « [LIEN DE DÉMONSTRATION] ».
- Idées de prochains formats : avant/après, faux message de client mécontent, « 3 outils gratuits ». Calendrier à compléter : 13, 17, 19-20 déc. et suivants.

### 14 déc. : décembre rempli (demande de l'utilisateur : « remplis tout le mois de décembre »)
- 8 nouvelles vidéos (numéro 66 37 82 13, aucun prix, étiquette IA), une tous les 2 jours pour éviter la limite mensuelle de Metricool (≈ 20 posts en décembre) : 17 déc. 10 h `kin-outils` (3 outils gratuits, id 467957727) ; 19 déc. 18 h `chat-lent` (467957868) ; 21 déc. 10 h `kin-excel` (467958007) ; 23 déc. 18 h `chat-rdv` (467958122) ; 25 déc. 10 h `kin-mdp` (467958225) ; 27 déc. 18 h `chat-formation` (467958341) ; 29 déc. 10 h `kin-annee` (467958509) ; 31 déc. 18 h `chat-bonneannee` (467958598).
- Calendrier de décembre complet : 14 réservation (ancienne), 15 kin-whatsapp, 16 e-learning (ancienne), 17 à 31 comme ci-dessus (1 jour sur 2). Si la limite n'est pas atteinte vers le 25 déc., ajouter des posts les jours intercalaires.
- Janvier : à voir avec l'utilisateur.

### Routines du 15 au 19 déc. (lues ensemble le 19 déc.)
- Publications 15 (kin-whatsapp), 16 (e-learning), 17 (kin-outils), 18 (chat-resto) et 19 déc. 18h (chat-lent) : toutes PUBLISHED sur les 5 réseaux, aucun échec. Prochain : 21 déc. 10h (kin-excel, en attente).
- Calendrier rempli jusqu'au 31 déc. ; quota Metricool OK. Jours intermédiaires (20, 22, 24, 26, 28, 30) à ajouter seulement si le quota le permet vers le 25.
- Commentaires YouTube : aucun sans réponse du propriétaire. Commentaire épinglé DevLink toujours avec « [LIEN DE DÉMONSTRATION] » (à corriger par Abdoul).
- Statistiques/concurrents non consultés (économie de crédits vidIQ). Janvier : attendre l'accord d'Abdoul.

### Routine du 20 déc.
- 19 déc. 18h (chat-lent) publié sur les 5 réseaux. Prochains : 21 déc. 10h (kin-excel) et 23 déc. 18h (chat-rdv), en attente, aucun échec.
- Commentaires YouTube : rien sans réponse. Pas de stats ni de veille concurrents (économie de crédits).

### Routine du 21 déc.
- 21 déc. 10h (kin-excel) publié sur les 5 réseaux. Prochains : 23 déc. 18h (chat-rdv), 25 déc. 10h (kin-mdp), en attente, aucun échec.
- Commentaires YouTube : rien de nouveau sans réponse. Pas de stats ni de veille (économie de crédits).

### 22 déc. : NOUVELLE DIRECTION demandée par Abdoul (lui-même à l'écran, réaliste)
- Retour : les vidéos chat/cinétiques lassent, stats jugées inacceptables. Il veut se voir LUI, réaliste, qui parle et bouge (bureau gaming, salon), pas une mascotte. Sujets : dev, actualités tech, projets ; rapide, fort, qui convertit (clients et aussi développeurs). Concurrents à étudier : internationaux.
- Vues médianes par vidéo (hors vidéos du 19 et 21 déc. encore jeunes sur TikTok) : TikTok 726 en nov., 624 en déc. ; Instagram 13 puis 4 ; Facebook 41 puis 48. Le style chat/cinétique n'a donc rien amélioré. Statistiques YouTube vides dans Metricool.
- Meilleures vidéos TikTok : OrientaML (1 224 vues, 16 j'aime), « Ton business perd des clients… » (756 vues, 24 j'aime), CADEV/DevLink (25 et 16 j'aime avec peu de vues). Le vrai projet et l'histoire personnelle font réagir plus que les conseils génériques.
- Formats qui marchent chez les créateurs dev internationaux : (a) face caméra court au bureau + écran incrusté + gros sous-titres ; (b) plan de bureau de 6 à 10 s en boucle avec liste de texte ou humour de développeur ; appel « Commente MOT, je t'envoie… ».
- Pistes d'animation : Canva H3 Max (15 s max, parle à l'écran, voix non clonée) ; ElevenLabs environ 3 900 crédits le clip (trop cher) ; vidIQ MiniMax H3 48 crédits les 8 s.
- Ses photos sont des données personnelles : jamais dans ce dépôt public.
- Essais du 22 déc. (Canva H3 Max, gratuit) : prise 1 (sweat noir à capuche, lunettes sur la tête) et prise 2 (t-shirt, parler plus calme). Retours d'Abdoul : GARDER le sweat à capuche et les lunettes sur la tête ; parler doucement, lèvres peu mobiles ; sa voix clonée de préférence (« pas grave » sinon) ; PLUS de carte de fin Aken ni de « devis gratuit », la vidéo finit sur lui ; ne plus recycler les anciennes références.
- Consigne de génération qui marche : plans taille ou poitrine (pas de très gros plan), voix basse, lèvres à peine ouvertes, mur nu (l'IA avait ajouté un trophée YouTube : à refuser ou recadrer).
- Limite IA mensuelle de Canva atteinte le 22 déc., retour le 1er janvier. Secours : vidIQ MiniMax H3, 120 crédits pour 3 scènes de 5 s (demander l'accord avant).
- Montage : `outils/studio2/build_face.py` + `videos_face.py` + `face.template.html` (sous-titres mot à mot, coupes des blancs, zooms, bruitages, musique basse, appel à commenter).
- PlugKit (plugkit.co) = service de PUBLICATION à 49 $/mois, équivalent de Metricool ; pas un outil de montage. Non retenu. `reel-kit` (GitHub, même auteur) = montage de vidéos face caméra avec Claude ; non installé, à analyser avant tout usage.
- **RÈGLE (Abdoul, 22 déc.) : à partir de maintenant TOUTES les nouvelles vidéos sont dans ce style** (lui à l'écran, sweat noir à capuche, lunettes sur la tête, bureau gaming, sous-titres mot à mot). Suivre les réactions (vues, likes, commentaires, abonnés) ; si ça prend, continuer ; sinon modifier jusqu'à ce que ça perce.
- **SA VRAIE VOIX d'abord** : ne pas publier la première vidéo `face-ia-dev-2` avec la voix IA. La vidéo est montée et validable ; il manque la voix clonée « Abdoul » (ElevenLabs, changeur de voix, env. 203 crédits). Refus du 22 déc. : clonage non inclus dans l'offre actuelle, il faut Starter (1 $ le premier mois jusqu'au 29 déc., puis 6 $/mois ; l'offre à 1 $ n'est pas garantie pour un ancien abonné). Abdoul s'en occupe.
- Chaîne qui marche : 3 scènes vidIQ MiniMax H3 (phrases dites à l'écran, photos en référence, 120 crédits) → assemblage → changeur de voix → `build_face.py`. vidIQ : 20 crédits restants, recharge le 1er janvier.
- **Retours d'Abdoul (22 déc., après la vidéo de 12 s)** : vidéos d'environ **1 MINUTE** ; **NE PLUS PARLER DE SES PROJETS** (OrientaML compris) ; sujets = actualité tech, IA, opinions ; visage trop figé (sourcils, éclairage « IA ») : lumière naturelle, pièce vécue, vraie peau, regards qui bougent. Il envoie lui-même les vocaux, je fournis le texte.
- Références : @sellmeparis (actu IA décortiquée, 70 s, 781 k vues), @mikalianov (bureau, plan simple, voix seule, 82 k vues pour 3,5 k abonnés), @maxime.astuces, @shubhamnocode (écran partagé). Guide réalisme : imagine.art/insights/how-to-make-ai-ugc.
- Coûts ElevenLabs estimés (10 000 crédits gratuits/mois, voix clonée et licence commerciale parole/musique exclues) : lèvres sur une vraie vidéo `eleven_lipsync_v1` ≈ 150 crédits/s ; photo + voix `heygen-avatar6-turbo` ≈ 325/s ; `heygen-avatar6` ≈ 650/s ; `veed-lipsync-v2` ≈ 425/s. Piste « vraie vidéo de lui + lipsync » **refusée** : sa vidéo de référence ne doit jamais apparaître ni servir de base, seulement d'exemple de gestes.
- Script en cours : OpenAI Voyager / GPT-Ada (source AFP du 22 déc. 2026).

## 22 déc. (suite) : vidéo « Voyager » avec sa vraie voix
- **Ses retours** : tête trop mobile et air arrogant → pro, chaleureux, tête droite ; décor collé derrière → il doit être fondu dans la pièce ; tout le corps doit bouger, pas seulement la tête ; voix plus vivante ; **ne plus brûler de crédits** (image validée avant toute vidéo).
- **Méthode** (guide adverthunt.com/formats/ugc-talking-head-ads + aide HeyGen) : image de départ recréée de zéro (pas une retouche), une seule source de lumière, fond net (pas de flou), cadrage à la taille avec mains visibles et bras posés sur le bureau, saisi en plein mot ; consigne de mouvement courte (un geste + une expression) ; caméra fixe.
- **Coûts réels ElevenLabs** : heygen-avatar6-turbo 303 crédits/s (arrondi à la seconde), image Seedream 5.5 212, Nano Banana 3 305, transcription ≈ 540 par prise de 97 s. Autres moteurs corps entier (HappyWan 9 090 les 15 s, Seedance 2.6 Flash 18 461) hors budget.
- **Voix** : prises 1 et 3 montées (hésitations coupées, « Spotify » dit à la place de Shopify supprimé), débit +6 %, intonation élargie avec Praat. Habillage : `outils/studio2/news-voyager.html` + `captions_voyager.py`.
- Reste : validation de l'image, puis UN clip face caméra de 15 s, montage, validation, publication.
- **Image « bureau » validée le 22 déc.** (« c'est parfait »). Voix `vif2` **refusée** (« trop pâle », enregistrée ailleurs, manque de puissance).
- **Coller la voix à l'image** (réponses d'ingénieurs du son, sound.stackexchange 30165 + forum Waves) : 1) énergie de la prise, 2) distance au micro et EQ, 3) réverbération de la même pièce sans pré-délai + fond de pièce continu. Outil : `outils/studio2/voix_scene.py` (gratuit, garde la durée, donc les lèvres). Limite : un traitement ne remplace pas une prise faite assis/debout, voix portée, téléphone à ~1 m.
- **Règle** : à chaque critique, chercher d'abord ce que font les spécialistes, puis corriger soi-même.

## 22 déc. (fin) : voix clonée gratuite + corps qui bouge
- **Voix** : clonée à partir de ses propres vocaux (à sa demande) avec Chatterbox multilingue V3 (modèle ouvert, licence MIT, tourne sur le processeur, 0 crédit) : `outils/studio2/voix_clone.py` (exagération 0.7, cfg 0.35). Ressemblance mesurée 0,92 (0,94 entre ses propres prises). La voix et ses extraits ne vont jamais dans ce dépôt.
- **Prononciation** : écrire à l'oreille (« Openne èï aï », « tchatte Jé Pé Té », « A, ème, dé », « l'i, a, », « Chopifaïe », « Voyadjeur »), puis vérifier par transcription (faster-whisper large-v3-turbo). Une seule génération à la fois, sinon le processeur sature.
- **Chaîne** : `voix_clone.py` → `assemble_voix.py` → `voix_scene.py entrée sortie 1 0.6` → `captions_voyager.py` → `render.js` (variable `DEBUT` pour rendre en 3 morceaux parallèles) → `monte_voyager.py`.
- **Corps** : Veo 3.1 Lite, 6 s en 720p sans son, 1 091 crédits : il tape sur son Lenovo ThinkPad, lit l'écran, ouvre les mains, se retourne vers la caméra. Consigne en temps minutés [00:00-00:01]… ; un seul clip donne 7 plans par recadrage.
- **Règle** : regard sur le PC quand il tape, mains libres ensuite, ne jamais rester figé, ne pas le laisser hors écran plus de 10 s environ.
- **Paroles à l'écran** : heygen-avatar6-turbo, accroche 1 515 + question finale 1 212 crédits ; image de départ de la fin = dernière image du clip Veo (raccord naturel). Le montage reprend le SON EXACT des clips pour que la bouche colle à la voix.
- **État** : vidéo finale montée (54 s), validée par Abdoul et programmée le 22 déc. à 12h08 (Metricool 480317930) sur Facebook, Instagram, TikTok, YouTube et Google. Solde ElevenLabs estimé ≈ 650 crédits.
- Mesuré, pas écouté : la voix et la bouche doivent être validées à l'oreille par Abdoul.
- **RÈGLE (Abdoul, 22 déc.) : toutes les prochaines vidéos suivent ce modèle** (lui qui parle, bouge et tape sur son ThinkPad, voix clonée, écrans d'info, actu/opinion) et s'améliorent selon les résultats du public. Comparer à 24 h, 72 h et 7 jours : vues, durée regardée, commentaires, partages, abonnés, face aux anciennes vidéos.
- **Livrer léger** : export final x264 CRF 24 + léger débruitage = 9 Mo pour 54 s (34 Mo avant), SSIM 0,99.

### Routine du 22 déc. (soir)
- Metricool : « Voyager » (480317930) publiée à 12h08 sur les 5 destinations, sans échec. Liens : facebook.com/reel/1164524003007380, instagram.com/reel/DhQBNDsT524, tiktok.com/@abdelkane_dev/video/7722099503980891414, youtube.com/shorts/xOx3uHZZEMg. Prévus : 23, 25, 27, 29, 31 déc.
- Statistiques de Voyager pas encore remontées dans Metricool après 7 h 40 (TikTok s'arrête au 18 déc., YouTube ne renvoie rien).
- **Base de comparaison (anciennes vidéos, 1er-21 déc., 15 par réseau, valeur médiane)** : TikTok 624 vues (max 1 224) ; Facebook 48 vues, 3 s regardées en moyenne ; Instagram 4 vues (max 112), souvent 80 % ou plus de départs avant 3 s. Presque aucun commentaire ni partage. À battre : durée regardée et commentaires d'abord.
- Commentaires YouTube NON lus : 3 crédits vidIQ restants, lecture = 5, crédits du jour déjà réclamés. À reprendre dès que le solde le permet. Concurrents non lancés pour la même raison.
- Textes LinkedIn, X, Telegram et WhatsApp fournis à Abdoul : les préparer avec chaque nouvelle vidéo.

### Routine du 23 déc. (soir)
- Metricool : post du 23 déc. 18 h (réservation) publié sur les 5 destinations, sans échec. Prévus : 25, 27, 29, 31 déc.
- Commentaires YouTube : aucun nouveau, aucun sans réponse. Aucune réponse publiée. (Reste le commentaire DevLink avec « [LIEN DE DÉMONSTRATION] » à corriger par Abdoul.)
- **« Voyager » à environ 32 h** : TikTok 407 vues, 10 j'aime, 1 commentaire (médiane des anciennes : 624 vues, mais plus vieilles) ; Facebook 112 vues, 5 s regardées en moyenne (anciennes : 48 vues, 3 s) ; Instagram 11 vues, 2,9 s, 75 % de départs avant 3 s (anciennes : 4 vues) ; YouTube 144 vues, 3 j'aime (anciennes récentes : 35 et 1 021 vues). Partages : 0.
- Lecture prudente : départ correct, meilleur sur Facebook et en j'aime TikTok (2,5 % des vues contre environ 1 %), mais la durée regardée reste très courte pour 54 s. Petits volumes : rien de prouvé. Metricool ne donne ni la durée regardée TikTok ni YouTube.
- À tester dans la prochaine vidéo : 25 à 35 s, information choc dans la première seconde (texte + parole), question posée plus tôt.
- **Sujet proposé (vérifié, à valider)** : WhatsApp bloque les assistants IA concurrents depuis mi-décembre 2026, dans la plupart des marchés ; l'Inde veut interroger Meta (18 déc.), le régulateur britannique a ordonné de maintenir les concurrents pendant son enquête (14 déc.). Cas du Mali non confirmé : ne pas l'affirmer. Sources : Storyboard18, Exchange4media, Daily Pioneer.
- vidIQ : +20 crédits du jour, 10 utilisés, 13 restants. Recherche concurrents reportée (plafond de 10 par jour atteint).

### Routines des 24 et 25 déc. (soir)
- La routine du 24 a lu les chiffres mais n'a été ni écrite ni résumée ; elle est regroupée ici.
- Metricool : post du 25 déc. 10 h (mots de passe) publié sur les 5 destinations, sans échec. Prévus : 27, 29, 31 déc.
- Commentaires YouTube : aucun nouveau, aucun sans réponse. Aucune réponse publiée.
- **« Voyager » à environ 80 h** : Facebook 117 vues, 4 s regardées en moyenne (anciennes : médiane 48 vues, 3 s) ; Instagram 91 vues, 1,2 s, 96 % de départs avant 3 s (anciennes : médiane 4 vues, maximum 112) ; YouTube 147 vues, 3 j'aime, 0 commentaire (récentes : 19, 45 et 1 019 vues) ; TikTok 407 vues, 10 j'aime, 1 commentaire. Partages Instagram et TikTok : 0.
- **Attention TikTok** : chiffres identiques au 23 déc. pour toutes les vidéos, et le post du 23 n'apparaît pas ; Metricool n'a sans doute pas actualisé. Ne pas conclure sur TikTok.
- **Bilan 72 h** : plus de vues que l'habitude sur Facebook et Instagram, mais presque plus de progression depuis le 24 et l'accroche ne retient pas (Instagram). Abonnés non mesurés.
- **Priorité de la prochaine vidéo : les 2 premières secondes.** Phrase choc dite tout de suite, mouvement dès la première image, gros texte ; durée 25 à 35 s.
- Script court « WhatsApp bloque les IA concurrentes » proposé le 23 déc. : pas encore de réponse d'Abdoul.
- vidIQ : 10 crédits utilisés le 24 et le 25, 33 restants. Recherche concurrents à faire en priorité le 26 (avant les autres lectures).

### 26 déc. : retour d'Abdoul et piste gratuite
- « Voyager » : environ 700 vues sur TikTok (lu par Abdoul dans l'appli ; Metricool restait à 407). Note d'Abdoul : **6/10**. À améliorer : sa vraie voix, d'autres scènes, plus de réalisme.
- **Rien de payant.** PC sans carte graphique (Intel Iris Xe) : le calcul doit se faire en ligne.
- Piste retenue à tester : Kaggle gratuit (environ 30 h de carte graphique par semaine, 2 × T4 16 Go, numéro de téléphone à vérifier ; à confirmer sur son compte). Lèvres : LatentSync 1.5 (environ 8 Go). Corps entier depuis une photo : InfiniteTalk (Apache 2.0, mode faible mémoire), faisabilité et durée sur T4 non prouvées. Montage : ici, gratuit.
- Le plus réaliste : de vrais plans filmés au téléphone, réutilisables, plus sa vraie voix. Ne jamais mettre ces fichiers sur le dépôt public.

### Routine du 26 déc. (soir)
- Metricool : aucune publication prévue ni échouée aujourd'hui. Prévus : 27 (18 h), 29 (10 h), 31 déc. (18 h).
- Commentaires YouTube : aucun nouveau, aucun sans réponse. Aucune réponse publiée.
- « Voyager » : Facebook 119 vues, Instagram 91 (stables). TikTok environ 700 selon l'appli d'Abdoul ; Metricool toujours bloqué à 407 et ne montre pas les posts des 23 et 25.
- **Concurrents (vidIQ, francophones, moins de 60 s)** : de petits comptes percent sur TikTok avec un simple plan face caméra, voix seule. @maxwel_ia : 55 abonnés, 13 s, une opinion (« Opus 5.6 écrase Astra 6.3 »), 22,6 K vues. @lys__sama : 22 s, coup de gueule, 40,2 K. @flodel.10 : 1 K abonnés, 50 s, 96,5 K. @abdoulive91 : 41 s, assis à un bureau, 533 K (gros compte).
- Points communs : la personne parle dès la première image ; une phrase tranchée écrite à l'écran ; décor simple ; 13 à 50 s. Attention : la recherche ne montre que des vidéos qui ont marché.
- **À appliquer** : opinion tranchée en première phrase, texte fixe à l'écran dès l'image 1, 15 à 25 s. Accroche WhatsApp : « WhatsApp choisit ton IA à ta place. »
- Tournage : Abdoul n'a pas de bureau (chaise, petite table, PC). Consignes et texte d'essai de 20 s donnés le 26 déc. ; décor remplaçable ici, angle de caméra non. **Essai vidéo attendu.**
- vidIQ : +20 crédits du jour, 10 utilisés, 43 restants. Une recherche concurrents faite cette semaine.

### Routine du 27 déc. (soir)
- Metricool : post du 27 déc. 18 h (formation) publié sur les 5 destinations, sans échec. Prévus : 29 (10 h), 31 déc. (18 h).
- Commentaires YouTube : aucun nouveau, aucun sans réponse. Aucune réponse publiée.
- **CORRECTION TikTok** : Metricool s'est actualisé. « Voyager » = **411 vues**, 10 j'aime, 1 commentaire, et non environ 700. Le post « mots de passe » du 25 déc. est à 707 : le chiffre de 700 lu dans l'appli vient probablement de lui (à confirmer par Abdoul). Le post du 23 est à 597, celui du 27 à 115 après 2 h.
- **« Voyager » à 5 jours** : TikTok 411 (sous la médiane de 624, mais plus de j'aime par vue : 2,4 % contre 1,1 à 1,3 % pour les posts des 23 et 25) ; Facebook 119, 4 s (au-dessus : 24 à 83) ; Instagram 91, 1,2 s, 96 % de départs avant 3 s (au-dessus en vues : 2 à 4) ; YouTube 148 (au-dessus de 19 et 52). Les vues ne montent plus.
- Lecture : le nouveau modèle gagne sur Facebook, Instagram et YouTube, perd en vues sur TikTok. Piste la plus probable : 54 s contre 17 à 22 s, et une accroche trop lente (non prouvé). Prochaine vidéo : 15 à 25 s.
- En attente : essai filmé de 20 s d'Abdoul.
- vidIQ : +20 crédits du jour, 10 utilisés, 53 restants.

### Routines des 28, 29, 30 et 31 déc. (entrée groupée : celles du 28 au 30 ont été coupées par des redémarrages)
- Metricool : post du 29 déc. 10 h (« Commence 2027 visible ») publié sur les 5 destinations. Rien de prévu les 28 et 30.
- **31 déc. 18 h (« Bonne année 2027 »)** : publié sur Facebook, Instagram, TikTok et Google. **YouTube en échec** : Metricool indique une limite temporaire de 4 vidéos YouTube par mois pour les comptes gratuits. Reprogrammé sur YouTube seul le 1er janv. à 10 h (id 496796613) ; non garanti si la limite n'est pas remise à zéro. **À vérifier le 1er janv.**
- **Nouvelle contrainte pour janvier** : compter 4 vidéos YouTube par mois via Metricool tant que la limite dure ; y réserver les meilleures.
- Étiquette IA Facebook : Metricool affiche maintenant `facebookData.isAiGenerated`, resté à « false » sur le post du 31. À mettre à « true » dans les prochains posts (champ non documenté : vérifier la réponse).
- Commentaire YouTube : réponse publiée le 31 déc. à @darkinside_off (vidéo « Mots de passe », commentaire du 28, retard de 3 jours). Aucun autre sans réponse.
- « Voyager » à 9 jours : Facebook 120 vues, 4 s ; Instagram 95 vues, 1,6 s, 94 % de départs avant 3 s ; TikTok 411 (chiffres Metricool figés depuis le 27) ; YouTube 148 le 27, non relu. Les vues ne montent plus.
- Post du 29 déc. : Facebook 9 vues, Instagram 3, très faible. TikTok pas encore visible dans Metricool.
- WhatsApp et IA (revu le 28) : blocage des assistants IA généralistes tiers depuis le 14 déc. dans la plupart des pays ; Mali non confirmé, ne pas l'affirmer.
- En attente d'Abdoul : essai filmé de 20 s et feu vert pour janvier (calendrier vide après le 1er janv.).
- vidIQ : crédits du jour ajoutés le 31, 6 utilisés, environ 92 restants.

### 31 déc. (nuit) : feu vert d'Abdoul pour janvier
- **Nouvelles règles, elles priment** : toutes les vidéos dans le style « Voyager », lui à l'écran avec son PC ; **durée environ 1 minute** (annule les « 15 à 25 s ») ; plus de vidéos de chat ni de texte animé ; viser vues et interactions ; étudier les concurrents et progresser à chaque vidéo.
- **Voix** : la voix clonée ne lui convient plus. Il écoute des échantillons et choisit UNE voix d'homme, gardée pour toutes les vidéos jusqu'à ce qu'il puisse mettre la sienne. Ne monter aucune vidéo avant son choix.
- Plan complet, script et sources : `CALENDRIER-JANVIER-2027.md`.
- « Bonne année » sur YouTube (1er janv.) passée en brouillon : ancien style, et le quota YouTube est réservé aux nouvelles vidéos.
- Concurrents (30 derniers jours) : ce qui dépasse le plus la médiane = plan unique face caméra, voix seule, phrase choc à l'écran dès l'image 1, conseil ou coup de gueule. Durées TikTok relevées : 13 à 41 s (la recherche était limitée à 45 s, donc elle ne dit rien des vidéos d'une minute).
- **Voix retenue (31 déc.)** : n° 3 « Koffi » (ElevenLabs `US7JNDBXysgQy5N58jgS`), sérieuse, à faire parler avec le naturel de la n° 6 « Tchala » (phrases courtes, pauses, tutoiement, jamais « gag »). Ton et vitesse adaptés à chaque vidéo. Bloqué tant que l'offre ElevenLabs Starter (6 $ par mois, usage commercial) n'est pas prise par Abdoul ; repli gratuit : n° 7 « Guillaume » (vidIQ).
- **Visage** : l'affiner à chaque vidéo (détails, peau, réalisme), à partir des images et clips existants.
- **Réponses à Abdoul : courtes et simples, toujours.**

### 31 déc. (suite) : consignes d'Abdoul sur le réalisme
- **Voix de départ : « Guillaume » (vidIQ `Qrl71rx6Yg8RvyPYRGCQ`)**, sans rien payer. **Outils gratuits seulement**, ne plus proposer de payant.
- **NE JAMAIS CHANGER SON VISAGE.** « Affiner » = enlever les défauts d'IA (peau, lumière, bords, dents, yeux), jamais les traits. Comparer chaque clip à l'image validée avant de montrer.
- **Frappe au clavier** : dans Voyager, trop rapide, doigts pas humains, et on ne sait pas ce qu'il tape. Désormais : frappe lente avec pauses, doigts peu montrés, et l'écran montre CE qu'il tape, en lien avec le sujet.
- Copier le comportement humain, même la paresse des gestes : hésiter, s'adosser, soupirer, se gratter, regarder ailleurs.
- **MÉTHODE PERMANENTE** : à chaque remarque d'Abdoul, chercher d'abord ce qu'en disent les spécialistes et les gens sur les réseaux, l'adapter à lui, puis lui dire en court ce qui est proposé pour qu'il dise s'il aime.
- Les étiquettes « contenu IA » des réseaux restent activées.
- **Réalisme, ce que disent les guides (31 déc., surtout des blogs de vendeurs, à tester)** : la consigne de Voyager disait « types quickly », d'où les doigts trop rapides.
  - Frappe : écrire « lent », jamais « vite » ; plans courts ; doigts loin de la caméra ou hors cadre ; couper avant la fin du geste. Repère humain : environ 52 mots par minute en moyenne, avec des pauses entre les phrases.
  - Corps : clignements irréguliers, regard qui quitte l'objectif, épaules qui bougent, changement d'appui, pas de pose figée entre deux phrases.
  - Visage : image de départ validée, plusieurs vraies photos nettes en référence, ne PAS redécrire son visage dans la consigne, pas de grand mouvement de tête, une seule chose changée par plan.
- Première vidéo (5 janv.) : proposition envoyée à Abdoul, en attente de son accord. Première étape : voix Guillaume (28 crédits au plus) + 1 plan de 15 s en 768p (environ 90 crédits, prix à reconfirmer par devis).

### 31 déc. (fin) : autonomie et variété
- **Publication** : Abdoul autorise à créer ET publier les vidéos de janvier au fur et à mesure, sans attendre son ordre (« tu as déjà tous les accès »). Gratuit seulement ; règles de fond inchangées (faits vérifiés, étiquettes IA, projets sensibles jamais cités).
- **Chaque vidéo a son style, son histoire, son lieu.** Pas toujours le bureau, pas toujours le PC, jamais les mêmes gestes. La frappe au clavier est facultative. Varier les angles dans la même pièce ; la personne doit être fondue dans le décor (même lumière, ombres, contact avec les objets).
- **Thèmes** : les choisir soi-même en étudiant les concurrents. Reprendre l'idée et le format qui marchent, en mieux ; jamais leurs images, leur voix ni leur texte mot pour mot.
- **Plan test (31 déc.)** : selfie dans une cour, 8 s, MiniMax H3 768p (48 crédits), 2 images de référence, visage fidèle. Recette voix : le modèle parle avec `spokenLine`, puis `vidiq_edit_media change_voice` vers Guillaume (3 crédits les 8 s, lèvres conservées) ; l'ambiance est perdue, la remettre au montage. Reste 2 crédits, +150 le 1er janv. à 01:44 UTC.
- Voix complète du 5 janv. déjà faite (48,8 s, 14 crédits) : `voiceoverId 00f55045-4b6b-4536-baf0-64b98cc6f495`. Source APA vérifiée.
- Modèle à suivre : @your_boy_alpha, 60 s, selfie dehors, alerte arnaques IA, 72,6K vues (96 fois sa médiane). Autres : @didichoco.business « 7 métiers qui vont disparaître » 86 s, 390,9K ; @sellmeparis démontage d'une rumeur IA 70 s, 781,5K.
- **Plan test cour : REFUSÉ par Abdoul (31 déc.)**. Mieux que Voyager, mais maison trop pauvre (il est informaticien) et bouche pas naturelle.
  - **Décors** : africains mais modernes et soignés, ni pauvres ni luxueux : salon d'appartement propre, balcon d'immeuble, café, espace de travail partagé, voiture, rue calme goudronnée. Jamais de cour en terre, tôle ou mur abîmé.
  - **Défauts vus image par image** : dents du bas trop blanches et trop visibles, bouche trop ouverte, lèvres trop roses, petit trait blanc au coin de la bouche, peau orange, soleil doré trop « cinéma », fond trop parfait, mangue rose.
  - **Vraie vidéo concurrente (@maxime.astuces, reel DgsaaZzoOOv, 125K)** : intérieur moderne, lumière plate, couleurs ternes, dents pas blanches, cheveux en désordre, visage très près, main dans le cadre, bandeau de texte dès la première image, images posées par-dessus.
  - **Corrections à tester** : lumière de fenêtre ou ciel gris (jamais de soleil doré), couleurs ternes, grain léger ; bouche peu ouverte, dents à peine visibles, diction détendue ; phrases courtes face caméra (3 à 5 s), puis captures et images par-dessus pendant que la voix continue ; bandeau de texte dès l'image 1.
  - **Contrôle obligatoire avant d'envoyer ou publier** : planche de la bouche à 6 images par seconde, puis comparaison côte à côte avec une vraie vidéo concurrente. Un gros défaut visible = on refait ou on ne publie pas.
- **Peau (31 déc., mesuré)** : saturation 42 % sur sa photo, 60 à 69 % dans le plan test (orange). `outils/studio2/rendu_telephone.sh` la ramène à 50-58 %, adoucit reflets et piqué, ajoute un grain fin. Mieux pour la teinte, mais ne recrée pas les pores : ça se joue à la génération. Mesurer la joue de chaque clip et viser 40 à 50 %.
- **Prochain test (1er janv., après 01:44 UTC, 8 s 768p = 48 crédits)** : salon d'appartement moderne ; référence = le portrait seul (l'autre image, déjà lissée par IA, peut rendre la peau cireuse) ; lumière de fenêtre neutre, ciel couvert ; demander teint naturel sans dominante, pores visibles, peau mate ; jamais « golden », « warm », « shine » ni « cinematic ». Corps pas figé : il s'assoit au bord du canapé en parlant, se frotte la nuque, une main entre dans le cadre, regard qui part puis revient, respiration visible. Bouche peu ouverte, diction détendue.
- **Texture = priorité numéro un d'Abdoul (31 déc.)**, sur TOUTE l'image : peau, murs, tissus, arbres, objets ; viser le rendu d'une très bonne caméra. Il a aimé la première correction.
  - Mesuré avec `outils/studio2/texture.py` : l'IA n'a pas trop peu de détails, elle a trop de contraste local (5,6 en plein soleil contre 3,7 sur la vidéo de @maxime.astuces et 1,3 sur le portrait), et ses zones lisses n'ont aucun grain.
  - `rendu_telephone.sh` v2 (réglages par défaut, validés à l'œil) : contraste local réduit, peau moins orange, hautes lumières douces, léger halo, sortie en 1080 de large, grain fin. Grain 14 = trop. À appliquer à TOUS les plans, avec les mêmes réglages, pour l'unité.
  - À la génération : demander des matières précises (tissu du canapé, enduit du mur, bois, coton du sweat) et une faible profondeur de champ naturelle. Le 2K natif coûte 176 crédits les 8 s : trop cher, rester en 768p.
- **Base de comparaison réelle (31 déc., 60 % de satisfaction d'Abdoul)** : couvertures de @marvinndiaye_ (DgqSUvySe_h, caméra pro), @luca.digit (Dg93WYPyjia), @sebastien.beaupied (Dg77k5lgDYj).
  - Correction : le contraste local dépend de la scène (un vrai téléphone dehors monte à 6,0, plus que l'IA). Ce n'est donc PAS le défaut principal. L'écart net est la couleur : saturation 9 à 29 % en vrai, 38 % en IA ; pixels très saturés 0 à 10 % en vrai, 17 % en IA. Réglage global passé à 0,78.
  - **Référence principale : @marvinndiaye_** (homme noir, entrepreneur) : lumière latérale douce, peau mate (saturation 45 %), fond gris neutre et légèrement flou, couleurs presque absentes sauf la peau, tissu avec coutures et plis visibles, regard hors caméra, corps occupé à quelque chose, texte noir sur bandeau blanc. S'inspirer du rendu, ne pas copier la personne ni la scène.
  - Rendu visé : hybride Sony type ZV-E10 II ou FX30 (les plus cités dans les guides), lumière principale douce à 45 degrés, un peu au-dessus des yeux, fond moins éclairé.
- **Décors validés par Abdoul (31 déc.)** : salon, chambre, atelier de travail, bureau (sa zone de confort). Dehors : seulement de beaux endroits (café soigné, terrasse, hôtel, immeuble moderne, rue propre). Changer de décor d’une vidéo à l’autre, jamais dans une même vidéo. L'image corrigée lui plaît (« beaucoup mieux »).
  - ANNULÉ : le découpage du 5 janv. en quatre lieux. Règle : une vidéo = un seul décor et un seul cadre. Voir `METHODE-VIDEO.md` (à lire avant chaque génération).
  - Vidéo du 5 janv. : tout dans le salon moderne.

## 1er janvier 2027 : test « salon »
Fait et envoyé à Abdoul, en attente de son avis, rien de publié. Méthode et défauts restants : `METHODE-VIDEO.md`.

## Point du 1er janvier 2027
- Scène de référence pour les vidéos avec personnage : développeur au bureau (image validée par lui : « tout est bon » sauf lèvres, affinées ensuite). Essai animé de 4 s envoyé, NON publié, en attente de son avis.
- Règles détaillées : `METHODE-VIDEO.md`. Calendrier : `CALENDRIER-JANVIER-2027.md`. Prochaine vidéo prévue : 5 janvier.
- Crédits vidIQ : 3 restants le 1er janvier (+20 par jour à réclamer, remise à zéro le 1er février). Génération d'images Canva en panne.

### Routine du 1er janv. 2027
- Metricool : « Bonne année » du 31 déc. publiée sur Facebook, Instagram, TikTok et Google ; échec YouTube (limite gratuite de 4 par mois), volontairement non reprogrammée (ancien style, quota gardé pour les nouvelles vidéos). Rien de programmé du 2 au 5 janv.
- Vues du 25 au 31 déc. (4 vidéos, ancien style) : TikTok 584 à 708 ; Instagram 3 à 6 ; Facebook 9 à 74. « Bonne année » (environ 26 h) : TikTok 669, Facebook 46, Instagram 3. Instagram : 60 à 80 % partent avant 3 s (très peu de vues, chiffre fragile).
- Commentaires YouTube NON vérifiés : 5 crédits nécessaires, 3 restants. Concurrents : non faits, même raison.
- Vidéo du 5 janv. : 10 secondes et texte validés par Abdoul. Il veut voir l'image corrigée d'abord ; génération prévue le 2 janv. à 00 h 06 (retour des crédits). Aucune animation ni publication sans son oui sur l'image.

## Point du 2 janvier 2027
- Image du bureau validée. Première vidéo bloquée par les crédits (Canva : limite jusqu'au 1er février ; vidIQ : 11). Crédits vidIQ RÉSERVÉS à cette vidéo : voir la fin de `CALENDRIER-JANVIER-2027.md`. Rien publié ni programmé.
