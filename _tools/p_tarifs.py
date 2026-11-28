# -*- coding: utf-8 -*-
from core import *

ROWS = [
    ("Toilettage complet — chien", "Bain, séchage, brossage, coupe, hygiène", "Selon race, taille et pelage"),
    ("Toilettage d'entretien — chien", "Bain, séchage, brossage, hygiène, sans coupe", "Selon taille et pelage"),
    ("Bain seul", "Bain, séchage, brossage rapide", "Selon taille et pelage"),
    ("Coupe seule", "Coupe ciseaux ou tondeuse sur animal propre", "Selon race et travaux"),
    ("Démêlage", "Retrait des nœuds et du sous-poil, facturé au temps passé", "Au temps passé"),
    ("Hygiène", "Griffes, oreilles, contours des yeux", "Forfait court"),
    ("Toilettage — chat", "Bain, séchage, brossage, nœuds si nécessaire", "Selon pelage et tempérament"),
    ("Premier rendez-vous — chiot", "Découverte, manipulation, bain ou brossage", "Tarif découverte"),
]

table_rows = "".join(
    "          <tr><td><strong>%s</strong></td><td class=\"muted\">%s</td><td>%s</td></tr>\n" % r
    for r in ROWS
)

body = """
  <section class="page-hero">
    <div class="wrap">
%(bc)s
      <p class="eyebrow">Tarifs</p>
      <h1>Un tarif annoncé avant la séance</h1>
      <p class="lead">Le prix d'un toilettage ne se devine pas à la race seule : il dépend de la taille, de l'état du pelage et du temps qu'il faudra réellement. Il est fixé avant de commencer, et il ne bouge plus.</p>
    </div>
  </section>

  <section class="section section-cream grain">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Comment se fixe le tarif</p>
        <h2>Trois choses, et rien d'autre</h2>
        <p class="lead">Pas de grille rigide qui punit les gros chiens et les vieux poils : un devis, expliqué, avant la séance.</p>
      </div>
      <div class="grid-3">
        <div class="panel reveal">
          <h3>%(paw)s La taille</h3>
          <p>Un chihuahua et un berger allemand ne demandent ni le même temps, ni la même quantité de produit, ni la même fatigue pour l'un comme pour l'autre.</p>
        </div>
        <div class="panel reveal" data-delay="1">
          <h3>%(paw)s L'état du pelage</h3>
          <p>Poil démêlé, sous-poil compacté, nœuds derrière les oreilles : le démêlage se facture au temps passé, jamais au forfait caché.</p>
        </div>
        <div class="panel reveal" data-delay="2">
          <h3>%(paw)s Le tempérament</h3>
          <p>Un animal qui a besoin de pauses demande plus de temps. Ce temps est compris dans le devis, pas facturé en supplément à la sortie.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-sand">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Les prestations</p>
        <h2>Ce qui est proposé</h2>
        <p class="lead">La colonne de droite indique la base de calcul. Le montant exact est donné par téléphone ou par e-mail, avant le rendez-vous.</p>
      </div>
      <div class="panel panel-table reveal">
        <table class="price-table">
          <caption>Tarifs TTC. Le devis précis est communiqué avant la séance.</caption>
          <thead>
            <tr><th scope="col">Prestation</th><th scope="col">Ce qui est compris</th><th scope="col">Base de calcul</th></tr>
          </thead>
          <tbody>
%(rows)s          </tbody>
        </table>
      </div>
      <div class="callout reveal">
        %(info)s
        <div>
          <p><strong>Pour obtenir un prix précis&nbsp;:</strong> envoyez la race (ou une photo), l'âge, le poids approximatif et l'état du pelage. Je réponds avec un montant, pas une fourchette floue. <a href="/contact">Me contacter</a>.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-cream">
    <div class="wrap">
      <div class="grid-2 u-start">
        <div class="reveal">
          <p class="eyebrow">Forfaits &amp; entretien</p>
          <h2>Revenir régulièrement</h2>
          <p class="lead">Un entretien tous les six à huit semaines coûte moins cher qu'un rattrapage sur un pelage laissé plusieurs mois.</p>
        </div>
        <div class="reveal" data-delay="1">
          <div class="panel">
            <h3>%(check)s Rythme conseillé</h3>
            <ul>
              <li>Poils longs ou à coupe : toutes les 6 à 8 semaines.</li>
              <li>Poils mi-longs : tous les 2 à 3 mois, avec un brossage régulier.</li>
              <li>Chats : selon le pelage, souvent 2 à 4 fois par an.</li>
              <li>Chiot : une première visite avant 6 mois, puis selon la croissance du poil.</li>
            </ul>
            <p class="u-note"><em>Ces repères sont indicatifs&nbsp;: on ajuste ensemble selon la réalité de votre animal.</em></p>
          </div>
        </div>
      </div>
    </div>
  </section>
%(cta)s
""" % {
    "bc": breadcrumb([("Accueil", "/"), ("Tarifs", None)]),
    "rows": table_rows,
    "paw": ico("paw"),
    "info": ico("info"),
    "check": ico("check"),
    "cta": cta_band(text="Le plus simple pour connaître le prix de votre animal : un message avec la race, l'âge et une photo. Je réponds avec un montant précis."),
}

jsonld = ld(breadcrumb_ld([("Accueil", "/"), ("Tarifs", "/tarifs")])) + ld({
    "@context": "https://schema.org",
    "@type": "OfferCatalog",
    "name": "Prestations de toilettage — Pawsitive Attitude by Amé",
    "url": SITE + "/tarifs",
    "itemListElement": [
        {"@type": "Offer",
         "itemOffered": {"@type": "Service", "name": name, "description": detail},
         "priceCurrency": "EUR",
         "availability": "https://schema.org/InStock",
         "url": SITE + "/tarifs"}
        for name, detail, _ in ROWS
    ],
})

page("tarifs.html",
     title="Tarifs de toilettage — Pawsitive Attitude by Amé, Écaussinnes",
     desc="Comment se fixe le prix d'un toilettage : taille, état du pelage, temps nécessaire. Devis annoncé avant la séance, sans supplément surprise. Écaussinnes.",
     body=body, canonical="/tarifs", jsonld=jsonld, active="tarifs")
