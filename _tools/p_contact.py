# -*- coding: utf-8 -*-
from core import *

body = """
  <section class="page-hero">
    <div class="wrap">
%(bc)s
      <p class="eyebrow">Contact</p>
      <h1>Prendre rendez-vous</h1>
      <p class="lead">Un animal à la fois, le temps qu'il faut : les places sont volontairement limitées. Un message suffit pour réserver la vôtre.</p>
    </div>
  </section>

  <section class="section section-cream grain">
    <div class="wrap">
      <div class="contact-cards-dark">
        <div class="grid-3">
          <a class="panel reveal u-plain" href="tel:+32499382168">
            <h3>%(phone)s Téléphone</h3>
            <p class="contact-big">0499 38 21 68</p>
            <p class="u-note">Appel ou SMS. Je rappelle entre deux séances.</p>
          </a>
          <a class="panel reveal u-plain" href="%(mail_link)s" data-delay="1">
            <h3>%(mail)s E-mail</h3>
            <p class="contact-big contact-big-sm">patte.amelie@gmail.com</p>
            <p class="u-note">Le plus pratique pour envoyer une photo et décrire votre animal.</p>
          </a>
          <div class="panel reveal" data-delay="2">
            <h3>%(pin)s Adresse</h3>
            <p class="contact-big">Rue des Digues 3<br>7190 Écaussinnes-d'Enghien</p>
            <p class="u-mb-0"><a class="link-arrow" href="https://www.google.com/maps/search/?api=1&amp;query=Rue+des+Digues+3,+7190+Ecaussinnes,+Belgique" target="_blank" rel="noopener">Itinéraire Google Maps %(arrow)s<span class="sr-only"> (nouvel onglet)</span></a></p>
          </div>
        </div>
      </div>

      <div class="grid-2 contact-lead">
        <div class="reveal">
          <p class="eyebrow">Comment ça se passe</p>
          <h2>Réserver, en trois temps</h2>
          <ol class="steps u-mt-md">
            <li class="step">
              <span class="step-num">01</span>
              <div>
                <h3>Vous m'écrivez</h3>
                <p>Race, âge, poids approximatif, état du pelage, tempérament, et une photo si c'est simple. Dites-moi aussi ce qui vous inquiète.</p>
              </div>
            </li>
            <li class="step">
              <span class="step-num">02</span>
              <div>
                <h3>Je vous réponds</h3>
                <p>Avec un créneau, une durée prévue et un prix. Pas de fourchette floue : un montant, annoncé avant la séance.</p>
              </div>
            </li>
            <li class="step">
              <span class="step-num">03</span>
              <div>
                <h3>On confirme</h3>
                <p>Le rendez-vous est bloqué pour vous seul. Si un imprévu arrive, un message suffit - dans les deux sens.</p>
              </div>
            </li>
          </ol>
        </div>
        <div class="reveal" data-delay="1">
          <div class="panel panel-accent">
            <h3>%(clock)s En pratique</h3>
            <ul>
              <li><strong>Uniquement sur rendez-vous</strong> - sans passage spontané.</li>
              <li>Un animal à la fois, pas de salle d'attente partagée.</li>
              <li>Prévoyez le temps annoncé : un animal détendu ne se bouscule pas.</li>
              <li>Pour un chiot, apportez le carnet de santé si c'est la première fois.</li>
              <li>Paiement sur place, à la fin de la séance.</li>
              <li>Déplacement à domicile possible&nbsp;: 5 € jusqu'à 15 km.</li>
            </ul>
            <p class="u-note"><em>Les disponibilités sont limitées, surtout en période de vacances. Réserver tôt reste la meilleure option.</em></p>
          </div>
          <div class="panel u-mt-panel">
            <h3>%(pin)s Venir</h3>
            <p class="u-tight">Rue des Digues 3, 7190 Écaussinnes-d'Enghien - Hainaut, à quelques minutes de Seneffe, Nivelles et Soignies.</p>
            <p class="u-mb-0"><a class="link-arrow" href="https://www.google.com/maps/search/?api=1&amp;query=Rue+des+Digues+3,+7190+Ecaussinnes,+Belgique" target="_blank" rel="noopener">Ouvrir l'itinéraire %(arrow)s<span class="sr-only"> (nouvel onglet)</span></a></p>
          </div>
        </div>
      </div>
    </div>
  </section>
%(cta)s
""" % {
    "bc": breadcrumb([("Accueil", "/"), ("Contact", None)]),
    "phone": ico("phone"),
    "mail": ico("mail"),
    "pin": ico("pin"),
    "clock": ico("clock"),
    "arrow": ico("arrow"),
    "mail_link": "mailto:patte.amelie@gmail.com?subject=Demande%20de%20rendez-vous",
    "cta": cta_band(title="Les disponibilités du moment",
                    text="Je ne publie pas de calendrier en ligne : les créneaux changent vite. Un appel ou un message, et je vous dis ce qui est possible."),
}

jsonld = ld(breadcrumb_ld([("Accueil", "/"), ("Contact", "/contact")])) + ld({
    "@context": "https://schema.org",
    "@type": "ContactPage",
    "name": "Contact - La Pawsitive Attitude by Amé",
    "url": SITE + "/contact",
    "mainEntity": {"@id": SITE + "/#salon"},
})

page("contact.html",
     title="Contact &amp; rendez-vous - La Pawsitive Attitude by Amé, Écaussinnes",
     desc="Prendre rendez-vous chez La Pawsitive Attitude by Amé à Écaussinnes-d'Enghien : 0499 38 21 68, patte.amelie@gmail.com, rue des Digues 3. Un animal à la fois, sur rendez-vous.",
     body=body, canonical="/contact", jsonld=jsonld, active="contact")
