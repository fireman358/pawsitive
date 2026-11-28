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
    dict(slug="salon", w=1200, h=900, href="/toilettage#chiens", delay=0, tag="Toutes races",
         alt="Toiletteuse au travail sur un petit chien dans un salon lumineux",
         title="Chiens",
         text="Bain, séchage, coupe et démêlage adaptés à la morphologie de votre chien, à son pelage et à son caractère.",
         items=["Bain &amp; séchage doux", "Coupe ciseaux ou tondeuse", "Démêlage &amp; sous-poil", "Griffes, oreilles, yeux"]),
    dict(slug="chat", w=1000, h=1250, href="/toilettage#chats", delay=1, tag="En douceur",
         alt="Chat gris allongé, détendu, sur un fond clair",
         title="Chats",
         text="Un chat ne se laisse pas faire ? C'est souvent une question de méthode, rarement de caractère.",
         items=["Bain &amp; séchage", "Brossage &amp; nœuds", "Chats âgés ou fragiles", "Zones sensibles"]),
    dict(slug="chiot", w=1200, h=900, href="/toilettage#chiots", delay=2, tag="Chiots",
         alt="Chiot tenu délicatement dans deux mains",
         title="Premiers pas",
         text="La première visite conditionne toutes les autres. On la prend le temps qu'il faut, sans objectif de résultat.",
         items=["Découverte du salon", "Manipulation &amp; brossage", "Bain d'apprentissage", "Conseils aux propriétaires"]),
]

GALLERY = [
    ("apres", 1100, 1375, "g-a", "Un cavalier king charles qui court dans l'herbe", "Après la séance, la queue qui remue"),
    ("salon", 1200, 900, "g-b", "Toiletteuse travaillant dans un salon de toilettage", "Le salon, côté table"),
    ("bain", 1000, 1250, "g-c", "Chien dans une baignoire de toilettage", "Le bain, sans précipitation"),
    ("bichon", 1000, 1000, "g-d", "Bichon frisé blanc en gros plan", "Un bichon fraîchement séché"),
    ("chat", 1000, 1250, "g-e", "Chat gris", "Les chats aussi ont droit au calme"),
]

body = """
  <section class="hero">
    <div class="wrap hero-inner">
      <div class="hero-copy">
        <p class="hero-baseline">%(paw)s Toilettage comportemental · Écaussinnes</p>
        <h1>Le toilettage, <em>du côté de l'animal.</em></h1>
        <p class="hero-lead">Bain, coupe, démêlage, soins : ici, tout se fait dans le calme et à son rythme. Un seul animal à la fois, pour prendre le temps qu'il faut — et pour que la séance reste un bon souvenir.</p>
        <div class="btn-row">
          <a class="btn" href="/contact">Prendre rendez-vous %(arrow)s</a>
          <a class="btn btn-ghost" href="/comportement">Comprendre l'approche</a>
        </div>
        <div class="hero-facts">
          <span>%(pin)s Rue des Digues, Écaussinnes</span>
          <span>%(clock)s Uniquement sur rendez-vous</span>
          <span>%(heart)s Chiens &amp; chats</span>
        </div>
      </div>
      <div class="hero-figure">
        <div class="hero-ring" aria-hidden="true"></div>
        <div class="hero-photo">
          <picture>
            <source srcset="/img/hero-chien.webp" type="image/webp">
            <img src="/img/hero-chien.jpg" alt="Petit chien aux longs poils, détendu, photographié en gros plan" width="1000" height="1250" fetchpriority="high" decoding="async">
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
          <h3>Un cadre calme</h3>
          <p>Pas de box, pas de file d'attente : un espace dédié, au calme, où l'animal peut souffler.</p>
        </article>
        <article class="pillar reveal" data-delay="1">
          %(hand)s
          <h3>À son rythme</h3>
          <p>Pauses, caresses et récompenses : on avance quand il est prêt, jamais avant.</p>
        </article>
        <article class="pillar reveal" data-delay="2">
          %(sparkle)s
          <h3>Formation comportementale</h3>
          <p>Des techniques de toilettage comportemental pour lire les signaux et respecter les limites.</p>
        </article>
        <article class="pillar reveal" data-delay="3">
          %(heart)s
          <h3>Une expérience positive</h3>
          <p>Il associe le toilettage à un moment de détente, pas à une contrainte à subir.</p>
        </article>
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
                <h3>On propose</h3>
                <p>Chaque geste est annoncé et récompensé. Si quelque chose bloque, on s'arrête et on y revient plus tard.</p>
              </div>
            </li>
            <li class="step">
              <span class="step-num">03</span>
              <div>
                <h3>On ancre</h3>
                <p>Séance après séance, le salon devient un endroit connu. Le rendez-vous suivant est plus simple — pour lui comme pour vous.</p>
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

  <section class="section section-sand" id="prestations">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Les prestations</p>
        <h2>Chiens, chats, premières fois</h2>
        <p class="lead">Trois façons d'entrer au salon — et la même exigence pour chacune : que l'animal en sorte détendu.</p>
      </div>
      <div class="cards">
%(cards)s
      </div>
      <p class="reveal u-mt-lg"><a class="link-arrow" href="/tarifs">Voir comment se fixe le tarif %(arrow)s</a></p>
    </div>
  </section>

  <section class="section section-cream about" id="amelie">
    <div class="wrap about-grid">
      <figure class="about-figure reveal">
        <div class="about-photo">
          <picture>
            <source srcset="/img/mains-chat.webp" type="image/webp">
            <img src="/img/mains-chat.jpg" alt="Une main caresse doucement la tête d'un chat tricolore" width="1000" height="1250" loading="lazy" decoding="async">
          </picture>
        </div>
        %(paw_seal)s
        <figcaption class="sr-only">Photo d'illustration</figcaption>
      </figure>
      <div class="about-body reveal" data-delay="1">
        <p class="eyebrow">La toiletteuse</p>
        <h2>Amélie Patte</h2>
        <p class="hand hand-quote">« Nos amis à quatre pattes, une vraie histoire d'amour depuis toujours. »</p>
        <p>J'ai choisi le toilettage comportemental parce que j'ai vu trop d'animaux ressortir d'une séance la queue basse — et trop de propriétaires s'excuser d'avoir un chien « difficile ».</p>
        <p>Ici, on ne force pas : on accompagne. Le bien-être de votre animal passe avant le résultat parfait sur la photo. Et parce que chaque animal est unique, je limite volontairement le nombre de rendez-vous : pour avoir le temps, à chaque fois.</p>
        <p class="signature">Amélie</p>
        <div class="about-meta">
          <span>%(sparkle)s Toilettage comportemental</span>
          <span>%(heart)s Chiens &amp; chats</span>
          <span>%(pin)s Écaussinnes</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-sand" id="galerie">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Le salon en images</p>
        <h2>Un aperçu</h2>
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
            <div class="faq-answer"><p>C'est même souvent pour eux qu'on travaille ainsi. On adapte la séance : durée plus courte, gestes fractionnés, pauses. Et si l'animal est trop en stress ce jour-là, on ne fait pas tout — on revient.</p></div>
          </details>
          <details class="faq-item">
            <summary>Combien de temps dure une séance&nbsp;?</summary>
            <div class="faq-answer"><p>Cela dépend de la taille, du pelage et du tempérament. Un premier rendez-vous dure plus longtemps qu'un entretien : le temps de la découverte fait partie du travail.</p></div>
          </details>
          <details class="faq-item">
            <summary>Pourquoi si peu de places&nbsp;?</summary>
            <div class="faq-answer"><p>Parce qu'un animal à la fois, sans chevauchement, prend du temps. C'est la condition pour rester calme et attentif du début à la fin.</p></div>
          </details>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-pine section-contact grain" id="contact">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Contact</p>
        <h2>Prendre rendez-vous</h2>
        <p class="lead">Les places sont volontairement limitées : un animal à la fois, le temps qu'il faut. Un message ou un appel suffit pour réserver la vôtre.</p>
      </div>
      <div class="contact-grid">
        <div class="contact-card reveal">
          <p class="label">%(phone)s Téléphone</p>
          <a class="big" href="tel:+32499382168">0499 38 21 68</a>
          <small>Appel ou SMS — je réponds entre deux séances.</small>
        </div>
        <div class="contact-card reveal" data-delay="1">
          <p class="label">%(mail)s E-mail</p>
          <a class="big" href="%(mail_link)s">patte.amelie@gmail.com</a>
          <small>Décrivez votre animal : race, âge, pelage, tempérament.</small>
        </div>
        <div class="contact-card reveal" data-delay="2">
          <p class="label">%(pin)s Adresse</p>
          <p class="big u-address">Rue des Digues 3<br>7190 Écaussinnes</p>
          <a href="https://www.google.com/maps/search/?api=1&amp;query=Rue+des+Digues+3,+7190+Ecaussinnes,+Belgique" target="_blank" rel="noopener">Itinéraire Google Maps<span class="sr-only"> (nouvel onglet)</span></a>
          <small>Écaussinnes-d'Enghien · Hainaut</small>
        </div>
      </div>
      <p class="contact-note reveal">%(info)s<span><strong>Uniquement sur rendez-vous.</strong> Les disponibilités sont limitées, surtout en période de vacances : écrivez-moi, je vous propose un créneau et je confirme chaque rendez-vous personnellement.</span></p>
      <div class="btn-row">
        <a class="btn btn-light" href="tel:+32499382168">Appeler maintenant %(phone)s</a>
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
    "chevron": ico("chevron"),
    "phone": ico("phone"),
    "mail": ico("mail"),
    "info": ico("info"),
    "mail_link": "mailto:patte.amelie@gmail.com?subject=Demande%20de%20rendez-vous",
    "paw_seal": '<span class="about-seal" aria-hidden="true">%s</span>' % ico("paw"),
    "cards": "".join(CARD.format(arrow=ico("arrow"), **c) for c in CARDS),
    "gallery": "".join(
        '<figure class="%s reveal"><picture><source srcset="/img/%s.webp" type="image/webp">'
        '<img src="/img/%s.jpg" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></picture>'
        '<figcaption>%s</figcaption></figure>' % (cls, slug, slug, alt, w, h, cap)
        for slug, w, h, cls, alt, cap in GALLERY
    ),
}

index_ld = ld({
    "@context": "https://schema.org",
    "@type": "HealthAndBeautyBusiness",
    "@id": SITE + "/#salon",
    "name": "Pawsitive Attitude by Amé",
    "alternateName": "Pawsitive Attitude",
    "description": "Toilettage comportemental pour chiens et chats à Écaussinnes : bain, coupe, démêlage et soins dans le calme, un animal à la fois.",
    "url": SITE + "/",
    "image": [SITE + "/img/og-image.jpg", SITE + "/img/hero-chien.jpg"],
    "logo": SITE + "/brand/icon-512.png",
    "slogan": "Le toilettage, du côté de l'animal.",
    "priceRange": "€€",
    "currenciesAccepted": "EUR",
    "founder": {"@type": "Person", "name": "Amélie Patte"},
    "telephone": "+32499382168",
    "email": "patte.amelie@gmail.com",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Rue des Digues 3",
        "postalCode": "7190",
        "addressLocality": "Écaussinnes",
        "addressRegion": "Hainaut",
        "addressCountry": "BE",
    },
    "areaServed": ["Écaussinnes", "Écaussinnes-d'Enghien", "Seneffe", "Nivelles", "Hainaut"],
    "hasMap": "https://www.google.com/maps/search/?api=1&query=Rue+des+Digues+3,+7190+Ecaussinnes,+Belgique",
    "knowsAbout": ["toilettage comportemental", "toilettage canin", "toilettage félin"],
    "vatID": "BE0827539266",
    "makesOffer": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Toilettage chien"}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Toilettage chat"}},
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Premier toilettage du chiot"}},
    ],
}) + ld({
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "Pawsitive Attitude by Amé",
    "url": SITE + "/",
    "inLanguage": "fr-BE",
    "publisher": {"@id": SITE + "/#salon"},
})

page("index.html",
     title="Pawsitive Attitude by Amé — toilettage comportemental à Écaussinnes",
     desc="Toilettage comportemental pour chiens et chats à Écaussinnes : bain, coupe, démêlage et soins dans le calme, un animal à la fois. Sur rendez-vous — 0499 38 21 68.",
     body=body, canonical="/", jsonld=index_ld, active=None)
