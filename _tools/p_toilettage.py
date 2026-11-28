# -*- coding: utf-8 -*-
from core import *

SERVICE = """
      <div class="grid-2 service-row" id="{anchor}">
        <div class="reveal">
          <p class="eyebrow">{eyebrow}</p>
          <h2>{title}</h2>
          <p class="lead">{lead}</p>
          <ul class="card-list u-mt-sm">{items}</ul>
          <p class="u-mt-sm"><a class="link-arrow" href="/tarifs">Comment se fixe le tarif {arrow}</a></p>
        </div>
        <div class="photo-frame {ratio} reveal" data-delay="1">
          <picture>
            <source srcset="/img/{slug}.webp" type="image/webp">
            <img src="/img/{slug}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">
          </picture>
        </div>
      </div>"""

SERVICES = [
    dict(anchor="chiens", eyebrow="Prestation 01", title="Chiens", slug="hero-chien", w=1000, h=1250,
         ratio="ratio-4-5",
         lead="Du bain de propreté au toilettage complet, selon la race, le poil et le caractère. On fait ce qui est utile, pas ce qui est prévu sur la fiche.",
         alt="Petit chien aux longs poils, détendu, en gros plan",
         items=["Bain &amp; séchage (séchoir réglable, jamais brûlant)",
                "Brossage, démêlage et dépoilage du sous-poil",
                "Coupe aux ciseaux ou à la tondeuse, selon le poil",
                "Hygiène : griffes, oreilles, contours des yeux",
                "Zones sensibles traitées en dernier, quand la confiance est là"]),
    dict(anchor="chats", eyebrow="Prestation 02", title="Chats", slug="chat", w=1000, h=1250,
         ratio="ratio-4-5",
         lead="Un chat ne se laisse pas porter : il se laisse convaincre. Bain court, brossage doux et beaucoup de patience, sans jamais le coincer.",
         alt="Chat gris allongé sur un fond clair",
         items=["Bain &amp; séchage doux, en plusieurs temps si besoin",
                "Brossage, retrait des nœuds et des bourres",
                "Chats âgés ou fragiles : positions adaptées, séance courte",
                "Contours des yeux et des oreilles si nécessaire",
                "Aucune contention forcée : si ça bloque, on arrête"]),
    dict(anchor="chiots", eyebrow="Prestation 03", title="Premiers pas", slug="chiot", w=1200, h=900,
         ratio="ratio-4-3",
         lead="La première visite n'a pas besoin d'être parfaite. Elle doit juste être assez agréable pour que la deuxième soit plus facile.",
         alt="Chiot tenu délicatement entre deux mains",
         items=["Découverte du salon sans outil, à son rythme",
                "Manipulation douce : pattes, oreilles, museau, queue",
                "Bain d'apprentissage, ou simplement un brossage",
                "Conseils d'entretien à la maison entre deux séances",
                "Objectif&nbsp;: un souvenir positif, pas un résultat"]),
]

def lis(items):
    return "".join('<li>%s<span>%s</span></li>' % (ico("check"), i) for i in items)


body = """
  <section class="page-hero">
    <div class="wrap">
%(bc)s
      <p class="eyebrow">Prestations</p>
      <h1>Du bain à la coupe, sans forcer</h1>
      <p class="lead">Chaque prestation commence par une question simple : qu'est-ce que cet animal est capable d'accepter aujourd'hui&nbsp;? Le reste s'organise autour.</p>
      <div class="btn-row">
        <a class="btn" href="/contact">Prendre rendez-vous %(arrow)s</a>
        <a class="btn btn-ghost" href="/tarifs">Comment se fixe le tarif</a>
      </div>
    </div>
  </section>

  <section class="section section-cream grain">
    <div class="wrap">
%(services)s
      <div class="panel reveal">
        <h3>%(sparkle)s Compris dans chaque rendez-vous</h3>
        <div class="grid-2 u-cols">
          <ul>
            <li>Un bilan avant de commencer, avec vos observations</li>
            <li>Une table réglable et un espace calme, sans autre animal</li>
          </ul>
          <ul>
            <li>Des produits adaptés au type de poil et à la peau</li>
            <li>Ce qui a été fait, ce qui reste à faire, et des conseils entre deux séances</li>
          </ul>
        </div>
      </div>
      <div class="callout reveal">
        %(info)s
        <div>
          <p><strong>Pas de tarif surprise.</strong> Le prix est annoncé avant la séance, en fonction de la taille, de l'état du pelage et du temps nécessaire. Il ne change pas après coup.</p>
          <p><a class="link-arrow" href="/tarifs">Voir comment se fixe le tarif %(arrow)s</a></p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-sand">
    <div class="wrap">
      <div class="grid-2">
        <div class="reveal">
          <p class="eyebrow">Entre deux séances</p>
          <h2>Ce qui change tout à la maison</h2>
          <p class="lead">Un toilettage réussi se joue autant chez vous qu'au salon. Trois habitudes simples évitent la plupart des nœuds et des séances d'urgence.</p>
        </div>
        <div class="reveal" data-delay="1">
          <ol class="steps">
            <li class="step">
              <span class="step-num">01</span>
              <div><h3>Un brossage court, souvent</h3><p>Cinq minutes deux fois par semaine valent mieux qu'une heure une fois par mois — surtout pour les poils longs et les sous-poils.</p></div>
            </li>
            <li class="step">
              <span class="step-num">02</span>
              <div><h3>Des mains partout</h3><p>Touchez les pattes, les oreilles, le museau, sans raison. Un animal habitué à être manipulé accepte beaucoup mieux le soin.</p></div>
            </li>
            <li class="step">
              <span class="step-num">03</span>
              <div><h3>Un rendez-vous avant les nœuds</h3><p>Un entretien régulier coûte moins de temps, moins d'argent et moins de stress qu'un rattrapage sur un pelage emmêlé.</p></div>
            </li>
          </ol>
        </div>
      </div>
    </div>
  </section>
%(cta)s
""" % {
    "bc": breadcrumb([("Accueil", "/"), ("Prestations", None)]),
    "services": "".join(SERVICE.format(arrow=ico("arrow"), items=lis(s["items"]), **{k: v for k, v in s.items() if k != "items"}) for s in SERVICES),
    "sparkle": ico("sparkle"),
    "info": ico("info"),
    "arrow": ico("arrow"),
    "cta": cta_band(),
}

jsonld = ld(breadcrumb_ld([("Accueil", "/"), ("Prestations", "/toilettage")])) + ld({
    "@context": "https://schema.org",
    "@type": "ItemList",
    "name": "Prestations de toilettage",
    "itemListElement": [
        {"@type": "ListItem", "position": i + 1,
         "item": {"@type": "Service", "name": s["title"],
                  "description": s["lead"],
                  "provider": {"@id": SITE + "/#salon"},
                  "url": SITE + "/toilettage#" + s["anchor"]}}
        for i, s in enumerate(SERVICES)
    ],
})

page("toilettage.html",
     title="Prestations de toilettage chien et chat — Pawsitive Attitude, Écaussinnes",
     desc="Bain, séchage, coupe, démêlage, hygiène et premiers pas du chiot : les prestations de toilettage comportemental pour chiens et chats à Écaussinnes.",
     body=body, canonical="/toilettage", jsonld=jsonld, active="toilettage")
