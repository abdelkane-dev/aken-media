"""Sous-titres de « Voyager » : heures relevées dans la transcription, reportées sur le montage voix (prise 1 et prise 3)."""
import json
# (heure source, début du morceau source, début dans le montage, [(mot, heure)…])
D=lambda a,b,s:[(w.split('@')[0].replace('_','\u00a0'),round(float(w.split('@')[1])-a+b,3)) for w in s.split()]
W=[
D(6.34,0,"Tu@6.4 crois@6.56 que_tu@6.78 utilises@6.96 la@7.34 *meilleure_IA@7.5 du_monde_?@8.26"),D(9.22,2.64,"*Non.@9.28"),
D(11.62,3.28,"La@11.68 meilleure,@11.84 on@12.36 te_la@12.46 *donne_pas.@12.68 Pas_du_tout.@13.24"),
D(14.18,5.84,"Cette@14.24 semaine,@14.46 *OpenAI,@14.96 la_boîte@15.96 derrière@16.34 *ChatGPT,@16.74"),
D(17.42,9.04,"a_lancé@17.46 un@17.88 programme@18.02 qui@18.5 s'appelle@18.62 *Voyager.@19.48"),
D(20.84,11.95,"Quelques@20.9 entreprises@21.24 *choisies@21.84 ont_accès@22.28 à_des_IA@22.88 *plus_puissantes@23.62 que_celles@24.3 du_public.@24.74"),
D(29.26,16.82,"Dedans,@29.32")+D(29.94,17.36,"tu_as@30.0")+D(30.88,17.88,"*AMD@30.94 qui_fait@31.56 des_puces@31.98"),
D(35.04,19.7,"et@35.1 *Epic_Games,@35.2 la_boîte@36.1 de_Fortnite.@36.94"),
D(38.9,22.82,"Leur@38.96 modèle@39.2 s'appelle@39.52 *GPT-Ada.@40.2"),D(41.7,25.22,"Toi_et_moi,@41.76 on@42.24 peut_pas@42.34 *l'acheter.@42.68"),
D(49.26,27.1,"Et@49.32 selon@49.44")+D(50.26,27.63,"le_site@50.28 *Axios,@50.82 certains@51.3 contrats@51.7 pourraient@52.1 valoir@52.44 des@52.78 centaines@52.98 de_millions@53.38 de_dollars.@53.94"),
D(54.94,32.23,"C'est@55.0 clairement@55.18 *pas_à_notre@55.54 *niveau.@55.94"),
D(55.18,33.92,"Il_y_a_l'IA@55.24 pour@55.92 *tout_le_monde,@56.16 il_y_a_l'IA@56.76 pour@57.24 *les_géants.@57.4"),
D(66.04,37.13,"Mais@66.1 franchement,@66.24")+D(69.56,38.01,"moi,@69.62 *ça_m'inquiète_pas.@69.84"),
D(69.56,38.01,"La_plupart@70.78 d'entre_nous,@71.22 on@71.88 n'exploite@72.0 *même_pas@72.64 *à_fond@73.02 celle_qu'on_a@73.34 dans@73.8 nos_téléphones.@73.94"),
D(77.14,43.38,"Celui@77.18 qui_va@77.38 *gagner,@77.64"),D(78.32,44.24,"ce_n'est_pas@78.36 celui@79.02 qui_a@79.28")+D(80.7,45.39,"l'IA@80.72 la_plus@80.96 *puissante.@81.24"),
D(80.7,45.39,"C'est_celui@81.64 qui_sait@82.02 *quoi@82.56")+D(83.27,47.61,"*lui_demander.@83.3"),D(84.62,48.65,"C'est_celui@84.68 qui_sait@85.12 comment@85.54 *l'utiliser.@85.84"),
D(91.8,50.77,"Donc_toi,@91.86 qu'est-ce_que@92.42 tu_en_penses_?@92.72"),D(93.46,52.41,"Tu_trouves@93.72 tout_ça@94.1 *normal_?@94.38"),D(95.38,54.07,"Dis-le_moi@95.42 *en_commentaire.@95.68")]
caps=[]
for seg in W:
    g=[];n=0
    for w,t in seg:
        L=len(w.strip('*'))
        if g and (n+L>19 or len(g)>=4): caps.append(g);g=[];n=0
        g.append(dict(t=w.lstrip('*'),at=t,c=1 if w[0]=='*' else 0));n+=L+1
    caps.append(g)
C=[dict(at=g[0]['at'],to=g[-1]['at']+1.0,w=g) for g in caps]
for a,b in zip(C,C[1:]): a['to']=min(a['to'],b['at'])
open('_news-voyager.html','w').write(open('news-voyager.html').read().replace('/*CAPS*/null',json.dumps(C,ensure_ascii=False)))
if __name__=='__main__':
    for c in C: print(c['at'],round(c['to'],2),' '.join(w['t'] for w in c['w']))
