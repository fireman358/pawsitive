# -*- coding: utf-8 -*-
from core import *

DOG_SMALL = [
    ("Bain + brushing", "35 à 42 €"),
    ("Bain + tonte / coupe + brushing", "40 à 45 €"),
    ("Soins spécifiques", "9 à 15 €"),
    ("Brossage / démêlage sans bain", "15 € / 15 min"),
    ("Coupe des ongles sans toilettage", "7 €"),
]
DOG_MED = [
    ("Bain + brushing", "45 à 55 €"),
    ("Bain + tonte / coupe + brushing", "50 à 60 €"),
    ("Trimming", "55 à 65 €"),
    ("Soins spécifiques", "10 à 19 €"),
]
DOG_LARGE = [
    ("Bain + brushing et/ou débourage", "55 € / heure"),
    ("Bain + tonte / coupe + brushing", "65 € / heure"),
    ("Brossage / démêlage sans bain", "45 € / heure"),
    ("Soins spécifiques", "19 à 29 €"),
    ("Coupe des ongles sans toilettage", "9 €"),
]
CHATS = [
    ("Toilettage complet, sans démêlage", "45 à 55 €"),
    ("Toilettage complet, avec démêlage", "55 à 75 €"),
    ("Toilettage sans bain", "25 € / 30 min"),
    ("Spécial Sphynx - gommage + bain", "28 €"),
    ("Coupe des ongles sans toilettage", "7 €"),
]
NAC = [
    ("Brossage et démêlage", "10 à 20 €"),
    ("Coupe des ongles sans toilettage", "5 €"),
    ("Bain", "25 à 30 €"),
    ("Tonte", "30 à 35 €"),
    ("Tonte + démêlage + bain", "35 à 45 €"),
]
OPTIONS = [
    ("Soins spécifiques - démêlant, antiparasitaire, protocoles", "10 à 19 €"),
    ("Brossage / démêlage sans bain", "45 € / heure"),
    ("Coupe des ongles sans toilettage", "7 €"),
    ("Prestation au-delà de 1 h 30", "+ 15 €"),
]


def price_table(rows, caption=""):
    body = "".join(
        "            <tr><td>%s</td><td class=\"price\">%s</td></tr>\n" % r for r in rows
    )
    cap = "          <caption>%s</caption>\n" % caption if caption else ""
    return """        <table class="price-table">
%s          <tbody>
%s          </tbody>
        </table>""" % (cap, body)


def dog_card(pill, weight, rows):
    return """
        <div class="price-card reveal">
          <p class="cat-pill">%s</p>
          <p class="cat-weight">%s</p>
%s
        </div>""" % (pill, weight, price_table(rows))


body = """
  <section class="page-hero">
    <div class="wrap">
%(bc)s
      <p class="eyebrow">Tarifs</p>
      <h1>Des prix clairs, annoncés avant la séance</h1>
      <p class="lead">Le tarif dépend du gabarit, du poil et de l'état de l'animal. Les fourchettes ci-dessous sont celles pratiquées au salon&nbsp;; le montant exact est confirmé avant de commencer. <strong>Tous les prix s'entendent TTC.</strong></p>
      <div class="btn-row">
        <a class="btn" href="/contact">Demander un tarif %(arrow)s</a>
        <a class="btn btn-ghost" href="tel:+32499382168">0499 38 21 68</a>
      </div>
    </div>
  </section>

  <section class="section section-cream grain" id="chiens">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Chiens</p>
        <h2>Trois gabarits, trois grilles</h2>
        <p class="lead">« Petit », « moyen » et « grand » se lisent au poids, mais aussi à la taille du poil et au temps de travail. Un chien très poilu peut relever du gabarit supérieur.</p>
      </div>
      <div class="grid-3">
%(dogs)s
      </div>
      <div class="callout reveal">
        %(info)s
        <div>
          <p><strong>Toute prestation au-delà de 1 h 30 : + 15 €.</strong> Cela concerne les gros poils, les sous-poils compacts et les animaux qui ont besoin de pauses - jamais une majoration « surprise » décidée à la sortie.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-sky" id="options">
    <div class="wrap">
      <div class="grid-2 u-start">
        <div class="reveal">
          <div class="sec-head">
            <p class="eyebrow">Options &amp; suppléments</p>
            <h2>Ce qui peut s'ajouter</h2>
            <p class="lead">Des prestations courtes, à prendre seules ou en complément d'un toilettage.</p>
          </div>
          <div class="panel">
%(options)s
          </div>
        </div>
        <div class="reveal" data-delay="1">
          <div class="panel panel-accent">
            <h3>%(pin)s À domicile</h3>
            <p>Possibilité de venir chercher votre loulou à domicile&nbsp;: <strong>forfait de 5 € jusqu'à 15 km</strong>.</p>
            <p class="u-mb-0">Pratique pour les animaux qui stressent en voiture, ou pour les propriétaires moins mobiles.</p>
          </div>
          <div class="panel u-mt-panel">
            <h3>%(clock)s Bon à savoir</h3>
            <ul>
              <li>Uniquement sur rendez-vous, pas de passage spontané.</li>
              <li>Tous les tarifs sont TTC.</li>
              <li>Paiement sur place, à la fin de la séance.</li>
              <li>Le devis est confirmé par téléphone ou par message avant le rendez-vous.</li>
              <li>Pour un animal très emmêlé, le démêlage est estimé au temps passé, jamais au forfait caché.</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-cream" id="chats">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Chats &amp; petits compagnons</p>
        <h2>Chats, lapins et cochons d'inde</h2>
        <p class="lead">Mêmes principes, autres gabarits : on adapte la durée et les gestes à des animaux plus petits, souvent plus sensibles à la manipulation.</p>
      </div>
      <div class="grid-2 u-start">
        <div class="price-card reveal">
          <p class="cat-pill">Chats</p>
          <p class="cat-weight">Toutes races, poils courts à longs</p>
%(chats)s
        </div>
        <div class="price-card reveal" data-delay="1" id="compagnons">
          <p class="cat-pill">Lapin &amp; cochon d'inde</p>
          <p class="cat-weight">Manipulation douce, pauses fréquentes</p>
%(nac)s
        </div>
      </div>
    </div>
  </section>

  <section class="section section-sky">
    <div class="wrap">
      <div class="grid-2 u-start">
        <div class="reveal">
          <p class="eyebrow">Forfaits &amp; entretien</p>
          <h2>Revenir régulièrement</h2>
          <p class="lead">Un entretien tous les six à huit semaines coûte moins cher qu'un rattrapage sur un pelage laissé plusieurs mois - et c'est beaucoup moins de stress pour l'animal.</p>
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
    "dogs": "\n".join([
        dog_card("Petit chien", "moins de 10 kg", DOG_SMALL),
        dog_card("Chien moyen", "de 10 à 20 kg", DOG_MED),
        dog_card("Grand chien", "plus de 20 kg", DOG_LARGE),
    ]),
    "options": price_table(OPTIONS),
    "chats": price_table(CHATS),
    "nac": price_table(NAC),
    "info": ico("info"),
    "pin": ico("pin"),
    "clock": ico("clock"),
    "check": ico("check"),
    "arrow": ico("arrow"),
    "cta": cta_band(text="Un doute sur le tarif de votre animal&nbsp;? Envoyez une photo et son gabarit : je réponds avec un montant précis, pas une fourchette floue."),
}

import re as _re

UNIT_TEXT = {"heure": "par heure", "15 min": "par 15 minutes", "30 min": "par 30 minutes"}


def offer_ld(prefix, name, price_str):
    """Construit une Offer avec le vrai prix lu dans la chaîne ('35 à 42 €', '55 € / heure', '+ 15 €', '7 €')."""
    ps = {"@type": "PriceSpecification", "priceCurrency": "EUR", "valueAddedTaxIncluded": True}
    m = _re.match(r"\+?\s*(\d+)\s*à\s*(\d+)\s*€", price_str)
    if m:
        ps["minPrice"], ps["maxPrice"] = m.group(1), m.group(2)
    else:
        m = _re.match(r"\+?\s*(\d+)\s*€(?:\s*/\s*(.+))?$", price_str)
        ps["price"] = m.group(1)
        if m.group(2):
            ps["unitText"] = UNIT_TEXT.get(m.group(2).strip(), m.group(2).strip())
    return {"@type": "Offer",
            "itemOffered": {"@type": "Service", "name": prefix + " " + name},
            "priceCurrency": "EUR",
            "priceSpecification": ps}


rows_ld = []
for name, price in DOG_SMALL:
    rows_ld.append(offer_ld("Chien (moins de 10 kg) :", name, price))
for name, price in DOG_MED:
    rows_ld.append(offer_ld("Chien (10 à 20 kg) :", name, price))
for name, price in DOG_LARGE:
    rows_ld.append(offer_ld("Chien (plus de 20 kg) :", name, price))
for name, price in CHATS:
    rows_ld.append(offer_ld("Chat :", name, price))
for name, price in NAC:
    rows_ld.append(offer_ld("Lapin / cochon d'inde :", name, price))
for name, price in OPTIONS:
    rows_ld.append(offer_ld("Option :", name, price))

jsonld = ld(breadcrumb_ld([("Accueil", "/"), ("Tarifs", "/tarifs")])) + ld({
    "@context": "https://schema.org",
    "@type": "OfferCatalog",
    "name": "Tarifs de toilettage - La Pawsitive Attitude by Amé",
    "url": SITE + "/tarifs",
    "itemListElement": rows_ld,
})

page("tarifs.html",
     title="Tarifs de toilettage - La Pawsitive Attitude by Amé, Écaussinnes",
     desc="Tarifs de toilettage chien (petit, moyen, grand), chat, lapin et cochon d'inde : de 5 à 75 € selon la prestation et le gabarit. Sur rendez-vous à Écaussinnes.",
     body=body, canonical="/tarifs", jsonld=jsonld, active="tarifs")
