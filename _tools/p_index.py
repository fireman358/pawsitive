# -*- coding: utf-8 -*-
from core import *

CARD = """
        <a class="card reveal" href="{href}" data-delay="{delay}">
          <div class="card-media">
            <picture>
              <source srcset="/img/{slug}.webp" type="image/webp">
              <img src="/img/{slug}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">
            </picture>
            <span class="card-tag">{tag}</span>
          </div>
          <div class="card-body">
            <h3>{title}</h3>
            <p>{text}</p>
            <ul class="card-list">{items}</ul>
            <span class="link-arrow">Découvrir {arrow}</span>
          </div>
        </a>"""

CARDS = [
    dict(slug="table", w=800, h=640, href="/toilettage#chiens", delay=0, tag="Toutes races",
         alt="Berger australien debout sur la table de toilettage, tenu par la toiletteuse",
         title="Chiens",
         text="Bain, brushing, coupe et démêlage, adaptés à la taille et au poil de votre chien. Du petit chien au grand, avec des tarifs par gabarit.",
         items=["Bain + brushing", "Tonte, coupe ou trimming", "Brossage &amp; démêlage", "Griffes, oreilles, contours des yeux"]),
    dict(slug="chat", w=1000, h=1250, href="/toilettage#chats", delay=1, tag="En douceur",
         alt="Chat gris allongé, détendu, sur un fond clair",
         title="Chats",
         text="Un chat ne se laisse pas faire ? C'est souvent une question de méthode, rarement de caractère.",
         items=["Toilettage complet", "Avec ou sans démêlage", "Spécial Sphynx", "Coupe des ongles"]),
    dict(slug="nac", w=1000, h=1000, href="/toilettage#compagnons", delay=2, tag="NAC",
         alt="Cochon d'inde brun et beige tenu délicatement dans une main",
         title="Petits compagnons",
         text="Lapins et cochons d'inde aussi : brossage, démêlage, bain, tonte et coupe des ongles, avec les mêmes précautions.",
         items=["Brossage &amp; démêlage", "Bain", "Tonte", "Coupe des ongles"]),
]

GALLERY = [
    ("stand", 1200, 900, "g-a", "Stand de présentation Pawsitive Attitude avec table, affiches et roll-up", "Le stand, hors du salon"),
    ("bain", 1000, 1250, "g-b", "Chien dans une baignoire de toilettage", "Le bain, sans précipitation"),
    ("sourire", 720, 960, "g-c", "Amélie Patte souriant avec un chiot mouillé dans les bras", "Après le bain, le sourire"),
    ("chat", 1000, 1250, "g-d", "Chat gris", "Les chats aussi ont droit au calme"),
    ("apres", 1100, 1375, "g-e", "Un cavalier king charles qui court dans l'herbe", "Après la séance"),
]

def card_html(c):
    c = dict(c)
    c["items"] = "".join('<li>%s<span>%s</span></li>' % (ico("check"), i) for i in c["items"])
    return CARD.format(arrow=ico("arrow"), **c)


body = """
  <section class="hero">
    <div class="wrap hero-inner">
      <div class="hero-copy">
        <p class="hero-baseline">%(paw)s Toilettage bien-être · Écaussinnes-d'Enghien</p>
        <h1>Le toilettage, <em>du côté de l'animal.</em></h1>
        <p class="hero-lead">Respect, écoute, bien-être : ici, tout se fait dans le calme et à son rythme. Un seul animal à la fois, pour prendre le temps qu'il faut - et pour que la séance reste un bon souvenir.</p>
        <div class="btn-row">
          <a class="btn" href="/contact">Prendre rendez-vous %(arrow)s</a>
          <a class="btn btn-ghost" href="/comportement">Comprendre l'approche</a>
        </div>
        <div class="hero-facts">
          <span>%(pin)s Rue des Digues 3, Écaussinnes-d'Enghien</span>
          <span>%(clock)s Uniquement sur RDV</span>
          <span>%(heart)s Chiens, chats &amp; petits compagnons</span>
        </div>
      </div>
      <div class="hero-figure">
        <div class="hero-ring" aria-hidden="true"></div>
        <div class="hero-photo">
          <picture>
            <source srcset="/img/atelier.webp" type="image/webp">
            <img src="/img/atelier.jpg" alt="Amélie Patte toilettant un berger australien sur la table de toilettage" width="1000" height="1250" fetchpriority="high" decoding="async">
          </picture>
        </div>
        <div class="hero-badge">
          %(paw)s
          <p><strong>Un animal à la fois</strong>Une attention vraiment personnalisée.</p>
        </div>
      </div>
    </div>
    <div class="wrap">
      <a class="hero-scroll" href="#promesse">Faire connaissance %(chevron)s</a>
    </div>
  </section>

  <section class="pillars" id="promesse">
    <div class="wrap">
      <div class="pillars-grid">
        <article class="pillar reveal">
          %(leaf)s
          <h3>Respect</h3>
          <p>Un espace dédié, sans box ni file d'attente. L'animal peut souffler, explorer, décider.</p>
        </article>
        <article class="pillar reveal" data-delay="1">
          %(hand)s
          <h3>Écoute</h3>
          <p>Posture, respiration, regard : on lit les signaux avant qu'ils ne deviennent un problème.</p>
        </article>
        <article class="pillar reveal" data-delay="2">
          %(sparkle)s
          <h3>Bien-être</h3>
          <p>Le bien-être passe avant la beauté - parce que la santé du pelage et de la peau en dépend.</p>
        </article>
        <article class="pillar reveal" data-delay="3">
          %(heart)s
          <h3>En collaboration</h3>
          <p>Chaque geste est proposé et récompensé. Le toilettage se fait avec l'animal, pas contre lui.</p>
        </article>
      </div>
    </div>
  </section>

  <section class="section section-sky" id="priorite">
    <div class="wrap wrap-narrow">
      <div class="prio reveal">
        <p class="prio-title hand">Ma priorité&nbsp;?</p>
        <p class="prio-text">Le bien-être de votre compagnon. Chaque animal est unique : je prends le temps d'écouter, de respecter son rythme et de créer une expérience positive et apaisante.</p>
        <p class="prio-sign">Amélie</p>
      </div>
    </div>
  </section>

  <section class="section section-cream grain" id="approche">
    <div class="wrap">
      <div class="approach-grid">
        <div class="reveal">
          <div class="sec-head">
            <p class="eyebrow">L'approche</p>
            <h2>Comprendre avant de toiletter</h2>
            <p class="lead">Un chien qui tremble sur la table, un chat qui se débat : ce n'est pas de la mauvaise volonté, c'est de la peur. Notre travail commence avant le premier coup de brosse.</p>
          </div>
          <ol class="steps">
            <li class="step">
              <span class="step-num">01</span>
              <div>
                <h3>On observe</h3>
                <p>Posture, respiration, regard : chaque animal a son seuil de tolérance. On le repère avant d'agir, pas après.</p>
              </div>
            </li>
            <li class="step">
              <span class="step-num">02</span>
              <div>
                <h3>On récompense</h3>
                <p>Chaque geste accepté est récompensé. Le renforcement positif, c'est ce qui transforme une contrainte en moment agréable.</p>
              </div>
            </li>
            <li class="step">
              <span class="step-num">03</span>
              <div>
                <h3>On ancre</h3>
                <p>Séance après séance, le salon devient un endroit connu. Le rendez-vous suivant est plus simple - pour lui comme pour vous.</p>
              </div>
            </li>
          </ol>
          <p><a class="link-arrow" href="/comportement">Lire l'approche en détail %(arrow)s</a></p>
        </div>
        <div class="approach-photo reveal" data-delay="1">
          <div class="photo-frame ratio-4-5">
            <picture>
              <source srcset="/img/chiot.webp" type="image/webp">
              <img src="/img/chiot.jpg" alt="Un chiot tenu délicatement entre deux mains" width="1200" height="900" loading="lazy" decoding="async">
            </picture>
          </div>
          <blockquote class="approach-quote">
            « On n'apprend pas à un animal à se laisser toiletter. On lui apprend qu'il n'a rien à craindre. »
            <cite>Le principe de la maison</cite>
          </blockquote>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-sky" id="prestations">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Les prestations</p>
        <h2>Chiens, chats, petits compagnons</h2>
        <p class="lead">Trois familles d'animaux, la même exigence : que chacun en sorte détendu. Et une attention particulière pour la première visite.</p>
      </div>
      <div class="cards">
%(cards)s
      </div>

      <div class="first-visit reveal">
        <div class="first-visit-media">
          <picture>
            <source srcset="/img/chiot.webp" type="image/webp">
            <img src="/img/chiot.jpg" alt="Chiot tenu délicatement dans deux mains" width="1200" height="900" loading="lazy" decoding="async">
          </picture>
        </div>
        <div class="first-visit-body">
          <p class="eyebrow">Premiers pas</p>
          <h3>Le premier rendez-vous d'un chiot</h3>
          <p>La première visite conditionne toutes les autres. On la prend le temps qu'il faut, sans objectif de résultat : découverte du salon, manipulation douce, bain ou simple brossage. L'objectif, c'est un bon souvenir.</p>
          <a class="link-arrow" href="/toilettage#chiots">Ce qui est prévu pour un chiot %(arrow)s</a>
        </div>
      </div>

      <p class="reveal u-mt-lg"><a class="link-arrow" href="/tarifs">Voir tous les tarifs %(arrow)s</a></p>
    </div>
  </section>

  <section class="section section-cream about" id="amelie">
    <div class="wrap about-grid">
      <figure class="about-figure reveal">
        <div class="about-photo">
          <picture>
            <source srcset="/img/amelie.webp" type="image/webp">
            <img src="/img/amelie.jpg" alt="Amélie Patte tenant un petit chien blanc contre elle, dans le salon" width="1000" height="1250" loading="lazy" decoding="async">
          </picture>
        </div>
        <figcaption>Amélie Patte, toiletteuse comportementale</figcaption>
      </figure>
      <div class="about-body reveal" data-delay="1">
        <p class="eyebrow">La toiletteuse</p>
        <h2>Amélie Patte</h2>
        <p class="hand hand-quote">« Nos amis à quatre pattes, une vraie histoire d'amour depuis toujours. »</p>
        <p>J'ai choisi le toilettage comportemental parce que j'ai vu trop d'animaux ressortir d'une séance la queue basse - et trop de propriétaires s'excuser d'avoir un chien « difficile ».</p>
        <p>Formée à l'école <strong>Feel Dog</strong>, je travaille en renforcement positif : le bien-être et le respect de l'animal passent avant la beauté, parce que la santé peut être affectée à long terme. Et parce que chaque animal est unique, je limite volontairement le nombre de rendez-vous : pour avoir le temps, à chaque fois.</p>
        <p class="signature">Amélie</p>
        <ul class="credentials">
          <li>%(check)s <span><strong>Toilettage comportemental</strong><br>Formation école Feel Dog</span></li>
          <li>%(check)s <span><strong>Premiers secours canin &amp; félin</strong><br>Certificat Humanimal - 14 h</span></li>
          <li>%(check)s <span><strong>Chiens, chats &amp; NAC</strong><br>Écaussinnes-d'Enghien</span></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section section-sky" id="galerie">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">En images</p>
        <h2>Le salon, le stand, les animaux</h2>
        <p class="lead">Des gestes lents, un espace calme, et des animaux qui repartent détendus.</p>
      </div>
      <div class="gallery">
%(gallery)s
      </div>
    </div>
  </section>

  <section class="section section-cream" id="questions">
    <div class="wrap">
      <div class="grid-2">
        <div class="reveal">
          <div class="sec-head">
            <p class="eyebrow">Questions fréquentes</p>
            <h2>Vous vous demandez…</h2>
            <p class="lead">Les trois questions qui reviennent le plus souvent avant un premier rendez-vous.</p>
          </div>
          <p><a class="btn btn-ghost" href="/faq">Toutes les questions %(arrow)s</a></p>
        </div>
        <div class="faq-list reveal" data-delay="1">
          <details class="faq-item">
            <summary>Mon chien est anxieux, est-ce que c'est possible&nbsp;?</summary>
            <div class="faq-answer"><p>C'est même souvent pour eux qu'on travaille ainsi. On adapte la séance : durée plus courte, gestes fractionnés, pauses. Et si l'animal est trop en stress ce jour-là, on ne fait pas tout - on revient.</p></div>
          </details>
          <details class="faq-item">
            <summary>Combien coûte un toilettage&nbsp;?</summary>
            <div class="faq-answer"><p>Pour un chien : de 35 à 42 € en bain + brushing (petit chien), 45 à 55 € (chien moyen), 55 € / heure (grand chien) ; avec tonte ou coupe : de 40 à 45 €, 50 à 60 € ou 65 € / heure. Les chats vont de 25 à 75 €. Tout est sur la page <a href="/tarifs">Tarifs</a>, avec les options et les suppléments.</p></div>
          </details>
          <details class="faq-item">
            <summary>Prenez-vous les lapins et les cochons d'inde&nbsp;?</summary>
            <div class="faq-answer"><p>Oui : brossage, démêlage, bain, tonte et coupe des ongles, de 5 à 45 € selon la prestation. Ces animaux sont manipulés très doucement, avec des pauses fréquentes.</p></div>
          </details>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-teal section-contact grain" id="contact">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Contact</p>
        <h2>Prendre rendez-vous</h2>
        <p class="lead">Uniquement sur rendez-vous : un animal à la fois, le temps qu'il faut. Un message ou un appel suffit pour réserver votre place.</p>
      </div>
      <div class="contact-grid">
        <div class="contact-card reveal">
          <p class="label">%(phone)s Téléphone</p>
          <a class="big" href="tel:+32499382168">0499 38 21 68</a>
          <small>Appel ou SMS - je réponds entre deux séances.</small>
        </div>
        <div class="contact-card reveal" data-delay="1">
          <p class="label">%(mail)s E-mail</p>
          <a class="big" href="%(mail_link)s">patte.amelie@gmail.com</a>
          <small>Décrivez votre animal : race, âge, pelage, tempérament.</small>
        </div>
        <div class="contact-card reveal" data-delay="2">
          <p class="label">%(pin)s Adresse</p>
          <p class="big u-address">Rue des Digues 3<br>7190 Écaussinnes-d'Enghien</p>
          <a href="https://www.google.com/maps/search/?api=1&amp;query=Rue+des+Digues+3,+7190+Ecaussinnes,+Belgique" target="_blank" rel="noopener">Itinéraire Google Maps<span class="sr-only"> (nouvel onglet)</span></a>
          <small>Hainaut · à quelques minutes de Seneffe et Nivelles</small>
        </div>
      </div>
      <p class="contact-note reveal">%(info)s<span><strong>Sur RDV uniquement.</strong> Les disponibilités sont limitées, surtout en période de vacances : écrivez-moi, je vous propose un créneau et je confirme chaque rendez-vous personnellement.</span></p>
      <div class="btn-row">
        <a class="btn btn-light" href="tel:+32499382168">%(phone)s Appeler maintenant</a>
        <a class="btn btn-ghost" href="%(mail_link)s">Envoyer un e-mail</a>
      </div>
    </div>
  </section>
""" % {
    "paw": ico("paw", "hero-baseline-paw"),
    "arrow": ico("arrow"),
    "pin": ico("pin"),
    "clock": ico("clock"),
    "heart": ico("heart"),
    "leaf": ico("leaf"),
    "hand": ico("hand"),
    "sparkle": ico("sparkle"),
    "check": ico("check"),
    "chevron": ico("chevron"),
    "phone": ico("phone"),
    "mail": ico("mail"),
    "info": ico("info"),
    "mail_link": "mailto:patte.amelie@gmail.com?subject=Demande%20de%20rendez-vous",
    "cards": "".join(card_html(c) for c in CARDS),
    "gallery": "".join(
        '<figure class="%s reveal" tabindex="0"><picture><source srcset="/img/%s.webp" type="image/webp">'
        '<img src="/img/%s.jpg" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></picture>'
        '<figcaption>%s</figcaption></figure>' % (cls, slug, slug, alt, w, h, cap)
        for slug, w, h, cls, alt, cap in GALLERY
    ),
}

index_ld = ld({
    "@context": "https://schema.org",
    "@type": "HealthAndBeautyBusiness",
    "@id": SITE + "/#salon",
    "name": "La Pawsitive Attitude by Amé",
    "alternateName": ["Pawsitive Attitude", "La Pawsitive Attitude"],
    "description": "Toilettage bien-être et comportemental pour chiens, chats, lapins et cochons d'inde à Écaussinnes-d'Enghien : bain, brushing, coupe, démêlage et soins dans le calme, un animal à la fois.",
    "url": SITE + "/",
    "image": [SITE + "/img/og-image.jpg", SITE + "/img/atelier.jpg", SITE + "/img/amelie.jpg"],
    "logo": SITE + "/brand/icon-512.png",
    "slogan": "Douceur, patience et confiance avant tout.",
    "priceRange": "à partir de 35 € TTC",
    "currenciesAccepted": "EUR",
    "founder": {"@type": "Person", "name": "Amélie Patte"},
    "telephone": "+32499382168",
    "email": "patte.amelie@gmail.com",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Rue des Digues 3",
        "postalCode": "7190",
        "addressLocality": "Écaussinnes-d'Enghien",
        "addressRegion": "Hainaut",
        "addressCountry": "BE",
    },
    "areaServed": ["Écaussinnes", "Écaussinnes-d'Enghien", "Seneffe", "Nivelles", "Soignies", "Hainaut"],
    "hasMap": "https://www.google.com/maps/search/?api=1&query=Rue+des+Digues+3,+7190+Ecaussinnes,+Belgique",
    "knowsAbout": ["toilettage comportemental", "toilettage canin", "toilettage félin", "premiers secours canin et félin"],
    "vatID": "BE0827539266",
    "makesOffer": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Toilettage chien"},
         "priceCurrency": "EUR", "priceSpecification": {"@type": "PriceSpecification", "minPrice": "35", "priceCurrency": "EUR", "valueAddedTaxIncluded": True}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Toilettage chat"},
         "priceCurrency": "EUR", "priceSpecification": {"@type": "PriceSpecification", "minPrice": "25", "maxPrice": "75", "priceCurrency": "EUR", "valueAddedTaxIncluded": True}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Toilettage lapin et cochon d'inde"},
         "priceCurrency": "EUR", "priceSpecification": {"@type": "PriceSpecification", "minPrice": "5", "maxPrice": "45", "priceCurrency": "EUR", "valueAddedTaxIncluded": True}},
    ],
}) + ld({
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "La Pawsitive Attitude by Amé",
    "url": SITE + "/",
    "inLanguage": "fr-BE",
    "publisher": {"@id": SITE + "/#salon"},
})

page("index.html",
     title="La Pawsitive Attitude by Amé - toilettage comportemental à Écaussinnes",
     desc="Toilettage bien-être et comportemental pour chiens, chats, lapins et cochons d'inde à Écaussinnes-d'Enghien. Un animal à la fois, sur rendez-vous - 0499 38 21 68.",
     body=body, canonical="/", jsonld=index_ld, active=None)
