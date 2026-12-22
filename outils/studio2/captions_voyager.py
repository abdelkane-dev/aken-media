"""Sous-titres de « Voyager » (voix clonée, 55 s) : mot@heure relevée dans la voix finale ; * = mot en couleur, _ = espace insécable."""
import json
L="""Tu@0.02 crois@0.1 que_tu@0.24 utilises@0.52 la@0.88 *meilleure_IA@0.98 du_monde_?@1.72 | *Non_!@2.38 | La@2.96 meilleure,@3.28 on_ne@3.66 te_la@3.92 *donne_pas.@4.08
Cette@4.98 semaine,@5.26 *OpenAI,@6.1 | la_boîte@7.04 derrière@7.5 *ChatGPT,@7.72 | a_lancé@8.86 un@9.5 programme@9.6 | qui@9.96 s'appelle@10.16 *Voyager.@10.46
Quelques@11.5 entreprises@11.8 *choisies@12.28 | ont_accès@12.72 à_des_IA@13.36 *plus_puissantes@14.18 | que_celles@14.88 *du_public.@15.2
Dedans,@15.98 il_y_a@16.6 *AMD,@17.08 | qui_fabrique@18.58 *des_puces,@19.22 | *Epic_Games,@19.84 la_boîte@20.94 de_Fortnite,@21.72 | et_même@22.24 *Shopify.@22.96
Leur@24.15 modèle@24.38 s'appelle@24.64 *GPT-Ada.@25.12 | Et@26.22 toi@26.8 et_moi,@26.96 | on_ne_peut@27.36 pas@27.6 *l'acheter.@27.72
Selon@28.62 le_site@28.96 *Axios,@29.34 | certains@30.1 contrats@30.48 | pourraient@30.94 valoir@31.2 | *des_centaines@31.54 de_millions@32.1 de_dollars.@32.52
Donc@33.55 il_y_a_l'IA@33.7 pour@34.46 *tout_le_monde,@35.12 | et_il_y_a@35.66 l'IA@36.32 pour@36.92 *les_géants.@37.24
Mais@39.06 franchement,@39.18 | moi,@39.6 *ça_ne@39.7 *m'inquiète_pas.@39.92
La_plupart@40.8 d'entre_nous,@41.28 | on_n'exploite@41.7 *même_pas@42.14 *à_fond@42.46 | celle_qu'on_a@42.76 dans_nos@43.18 *téléphones.@43.38
Celui@44.28 qui_va@44.58 *gagner,@44.82 | ce_n'est_pas@45.34 celui@45.92 qui_a@46.18 | l'IA@46.54 *la_plus@47.4 *puissante.@47.94
C'est_celui@48.95 qui_sait@49.34 | *quoi_lui@49.58 *demander.@49.86
Et_toi,@50.68 | tu_trouves@51.2 ça@51.56 *normal_?@51.68 | Dis-le-moi@52.36 *en_commentaire.@52.74"""
C=[]
for g in L.replace('\n',' | ').split(' | '):
    w=[dict(t=a.split('@')[0].lstrip('*').replace('_','\u00a0'),at=float(a.split('@')[1]),c=int(a[0]=='*')) for a in g.split()]
    C.append(dict(at=w[0]['at'],to=w[-1]['at']+1.1,w=w))
for a,b in zip(C,C[1:]): a['to']=min(a['to'],b['at'])
open('_news-voyager.html','w').write(open('news-voyager.html').read().replace('/*CAPS*/null',json.dumps(C,ensure_ascii=False)))
