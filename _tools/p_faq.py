# -*- coding: utf-8 -*-
from core import *

QA = [
    ("Combien coûte un toilettage&nbsp;?",
     "Pour un chien : de 35 à 42 € pour un petit chien (bain + brushing), 45 à 55 € pour un chien moyen, et 55 €/heure pour un grand chien. "
     "Avec tonte ou coupe, comptez 40 à 45 € (petit), 50 à 60 € (moyen), 65 €/heure (grand). Pour un chat : de 25 à 75 €. "
     "Les lapins et cochons d'inde vont de 5 à 45 €. Tout est détaillé sur la page Tarifs."),
    ("Mon chien est anxieux, peureux ou réactif : est-ce que c'est possible&nbsp;?",
     "Oui, et c'est souvent pour ces animaux qu'on travaille ainsi. La séance sera plus courte, fractionnée, avec des pauses et des récompenses. "
     "Selon son état, on ne fera peut-être pas tout du premier coup — mais ce qui sera fait le sera sans le mettre en difficulté. "
     "Prévenez-moi à la réservation : je prévois le temps nécessaire."),
    ("Combien de temps dure une séance&nbsp;?",
     "Cela dépend du gabarit, du pelage et du tempérament. Un premier rendez-vous est toujours plus long qu'un entretien, parce que "
     "la découverte fait partie du travail. Au-delà de 1 h 30, un supplément de 15 € s'applique — annoncé avant, jamais après."),
    ("Vous déplacez-vous à domicile&nbsp;?",
     "Oui, possibilité de venir chercher votre animal à domicile pour un forfait de 5 € jusqu'à 15 km. C'est pratique pour les animaux "
     "qui stressent en voiture, ou pour les propriétaires moins mobiles."),
    ("Pourquoi y a-t-il si peu de places&nbsp;?",
     "Parce qu'il n'y a qu'un animal à la fois, sans chevauchement de rendez-vous. C'est la condition pour rester calme, attentif et "
     "disponible du début à la fin. Les disponibilités sont donc limitées, surtout en période de vacances."),
    ("Faut-il que mon animal soit propre ou brossé avant de venir&nbsp;?",
     "Non. Un animal qui arrive avec des nœuds, de la boue ou un sous-poil compacté, c'est le quotidien du métier. En revanche, "
     "signalez-le à la réservation : cela change le temps nécessaire et donc le devis."),
    ("Est-ce que vous endormez ou tranquillisez les animaux&nbsp;?",
     "Non. Aucune sédation n'est pratiquée : c'est un acte vétérinaire. Si un animal est trop en stress pour un soin serein, "
     "on s'arrête et on en reparle — parfois avec l'appui d'un vétérinaire comportementaliste."),
    ("Prenez-vous les chats, les lapins et les cochons d'inde&nbsp;?",
     "Oui. Pour les chats : toilettage complet avec ou sans démêlage, toilettage sans bain, spécial Sphynx, coupe des ongles. "
     "Pour les lapins et cochons d'inde : brossage, démêlage, bain, tonte et coupe des ongles, avec une manipulation très douce."),
    ("À partir de quel âge peut-on venir&nbsp;?",
     "Le plus tôt est le mieux, dès que le chiot est vacciné et que le vétérinaire donne son accord. Une première visite avant "
     "6 mois, même courte, facilite énormément les toilettages suivants."),
    ("Mon animal est âgé ou a des problèmes de santé : est-ce adapté&nbsp;?",
     "Oui, avec des adaptations : séance plus courte, positions confortables, gestes limités à l'essentiel. Dites-moi ce que le "
     "vétérinaire a recommandé (arthrose, cœur, peau fragile) : j'en tiens compte."),
    ("Que se passe-t-il si mon animal ne supporte pas la séance&nbsp;?",
     "On arrête. Vous repartez avec ce qui a pu être fait, une explication de ce qui a bloqué, et éventuellement une proposition "
     "pour la fois suivante. Forcer produirait l'inverse de ce qu'on cherche."),
    ("Comment prendre rendez-vous&nbsp;?",
     "Par téléphone au 0499 38 21 68, ou par e-mail à patte.amelie@gmail.com avec la race, l'âge et une photo si possible. "
     "Uniquement sur rendez-vous : je confirme chaque rendez-vous personnellement."),
    ("Où se trouve le salon et comment venir&nbsp;?",
     "Rue des Digues 3, à Écaussinnes-d'Enghien (7190), en Hainaut. Un lien d'itinéraire Google Maps est disponible sur la page Contact. "
     "Le salon se trouve en zone résidentielle : prévoyez quelques minutes pour vous garer."),
    ("Faut-il apporter quelque chose&nbsp;?",
     "Votre animal, sa laisse ou son sac de transport, et si possible son carnet de santé pour un premier rendez-vous. "
     "Pour un animal qui a un jouet ou un tissu rassurant, apportez-le : ça aide à l'accueil."),
]

items = "".join(
    """          <details class="faq-item">
            <summary>%s</summary>
            <div class="faq-answer"><p>%s</p></div>
          </details>
""" % qa for qa in QA
)

body = """
  <section class="page-hero">
    <div class="wrap">
%(bc)s
      <p class="eyebrow">Questions fréquentes</p>
      <h1>Ce qu'on me demande le plus souvent</h1>
      <p class="lead">Quatorze questions posées avant un premier rendez-vous — et des réponses franches, y compris quand elles ne sont pas commerciales.</p>
    </div>
  </section>

  <section class="section section-cream grain">
    <div class="wrap wrap-narrow">
      <div class="faq-list reveal">
%(items)s      </div>
    </div>
  </section>
%(cta)s
""" % {
    "bc": breadcrumb([("Accueil", "/"), ("FAQ", None)]),
    "items": items,
    "cta": cta_band(title="Une autre question&nbsp;?",
                    text="Écrivez-moi ou appelez-moi : je réponds personnellement, entre deux séances."),
}

jsonld = ld(breadcrumb_ld([("Accueil", "/"), ("FAQ", "/faq")])) + ld({
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": q.replace("&nbsp;", " "),
         "acceptedAnswer": {"@type": "Answer", "text": a}}
        for q, a in QA
    ],
})

page("faq.html",
     title="Questions fréquentes sur le toilettage — La Pawsitive Attitude, Écaussinnes",
     desc="Tarifs, animal anxieux, chats, lapins et cochons d'inde, chiots, déplacement à domicile : les réponses aux questions fréquentes sur le toilettage à Écaussinnes.",
     body=body, canonical="/faq", jsonld=jsonld, active="faq")
