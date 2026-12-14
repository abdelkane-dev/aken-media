# Règles : aucun prix dans les vidéos ; numéro WhatsApp Business : +223 66 37 82 13 (agent IA qui répond).
VIDEOS = {
 "chat-site": dict(dur=22.0, end=19.4,
  hook=dict(start=0.0, end=1.6, html='UN CLIENT TE DEMANDE<br><span>UN SITE POUR SON COMMERCE</span> 👀'),
  msgs=[
   dict(side='in',  at=1.5,  time='10:41', html='Salut 👋 j\'ai un commerce, vous pouvez me faire un site&nbsp;?'),
   dict(side='out', typ=3.3, at=4.1,  time='10:42', html='Oui bien sûr ! Site vitrine, <b>boutique en ligne</b>, application 👌 Tu fais quoi comme activité&nbsp;?', punch=True),
   dict(side='in',  at=6.9,  time='10:42', html='Je vends des vêtements 👗'),
   dict(side='out', typ=8.0, at=8.8,  time='10:43', html='Parfait 🔥 On prépare ta boutique avec paiement <b>Wave</b> et <b>Orange Money</b> 📱', punch=True),
   dict(side='in',  at=11.8, time='10:43', html='Et si j\'ai une question après&nbsp;?'),
   dict(side='out', typ=12.9, at=13.7, time='10:44', html='On te suit <b>après la livraison</b> 🤝 Tu n\'es jamais seul', punch=True),
   dict(side='in',  at=16.0, time='10:45', html='Ok je veux le mien 🙌'),
   dict(side='out', typ=17.0, at=17.7, time='10:45', html='Écris-nous sur <b>WhatsApp</b> 👇 Notre assistant te répond'),
  ]),
 "chat-resto": dict(dur=22.0, end=19.4,
  hook=dict(start=0.0, end=1.6, html='UN RESTAURATEUR<br><span>VEUT UNE APPLI</span> 🍽️'),
  msgs=[
   dict(side='in',  at=1.5,  time='15:12', html='Salut 👋 je veux une application pour mon restaurant 🍽️'),
   dict(side='out', typ=3.3, at=4.1,  time='15:12', html='Super idée ! Commandes, réservations, menu en ligne… Qu\'est-ce qui te serait le plus <b>utile</b>&nbsp;?', punch=True),
   dict(side='in',  at=7.0,  time='15:13', html='Que mes clients commandent depuis leur téléphone 📱'),
   dict(side='out', typ=8.2, at=9.0,  time='15:13', html='On peut faire ça ✅ <b>Commande en ligne</b> et paiement Wave ou Orange Money', punch=True),
   dict(side='in',  at=12.0, time='15:14', html='Et si ça bug&nbsp;?'),
   dict(side='out', typ=13.0, at=13.8, time='15:14', html='On reste là <b>après la livraison</b> 🤝 Tu nous écris sur WhatsApp', punch=True),
   dict(side='in',  at=16.2, time='15:15', html='Ok, je vous écris maintenant 🙌'),
   dict(side='out', typ=17.1, at=17.8, time='15:15', html='On t\'attend 👇 Notre assistant te répond <b>directement</b>'),
  ]),
}
