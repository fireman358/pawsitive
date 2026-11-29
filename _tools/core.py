# -*- coding: utf-8 -*-
"""Génère les pages statiques de Pawsitive Attitude by Amé.

Ce script n'est PAS nécessaire au fonctionnement du site : il sert à assembler
les pages (en-tête, pied de page et données structurées communs) sans les
recopier à la main. Le site publié ne contient que du HTML/CSS/JS statique.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
SITE = "https://pawsitive-attitude.be"

# ---------------------------------------------------------------- icônes SVG
ICONS = {
    "phone": '<path d="M6.4 3.5h2.8l1.6 3.9-2 1.4a12.4 12.4 0 0 0 6.4 6.4l1.4-2 3.9 1.6v2.8a2 2 0 0 1-2.2 2A16.6 16.6 0 0 1 4.4 5.7a2 2 0 0 1 2-2.2Z"/>',
    "mail": '<path d="M3 6.6h18v10.8H3z"/><path d="M3.4 7.2 12 13.4l8.6-6.2"/>',
    "pin": '<path d="M12 20.8s6.8-6.1 6.8-10.8a6.8 6.8 0 1 0-13.6 0c0 4.7 6.8 10.8 6.8 10.8Z"/><circle cx="12" cy="9.8" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="8.4"/><path d="M12 7.4V12l3.1 1.9"/>',
    "calendar": '<rect x="3.6" y="5.2" width="16.8" height="15" rx="2.2"/><path d="M8.2 3v4.2M15.8 3v4.2M3.6 10.2h16.8"/>',
    "heart": '<path d="M12 20.2s-7.2-4.4-7.2-9.3A4.4 4.4 0 0 1 12 7.4a4.4 4.4 0 0 1 7.2 3.5c0 4.9-7.2 9.3-7.2 9.3Z"/>',
    "check": '<path d="M4.8 12.6 9.4 17 19 6.8"/>',
    "x": '<path d="M6.4 6.4 17.6 17.6M17.6 6.4 6.4 17.6"/>',
    "arrow": '<path d="M4 12h15"/><path d="M13 6l6 6-6 6"/>',
    "chevron": '<path d="M6 9.4 12 15.4 18 9.4"/>',
    "info": '<circle cx="12" cy="12" r="8.4"/><path d="M12 11v5.6"/><path d="M12 7.6h.01"/>',
    "sparkle": '<path d="M12 3.2 13.9 9 19.6 10.9 13.9 12.8 12 18.6 10.1 12.8 4.4 10.9 10.1 9 12 3.2Z"/><path d="M18.4 16.4l.6 1.9 1.9.6-1.9.6-.6 1.9-.6-1.9-1.9-.6 1.9-.6.6-1.9Z"/>',
    "leaf": '<path d="M20.2 3.8C10.4 3.8 3.8 8.8 3.8 16.1c0 1.3.2 2.3.5 3.1 8.8 1.4 16-5.9 15.9-15.4Z"/><path d="M6.6 19.4C8.4 14 11.4 10.6 16 8.4"/>',
    "hand": '<path d="M8.6 13.2V6.9a1.6 1.6 0 0 1 3.2 0v5.6"/><path d="M11.8 12V5.4a1.6 1.6 0 0 1 3.2 0v7.2"/><path d="M15 12.6V7.8a1.6 1.6 0 0 1 3.2 0v6.4c0 3.6-2.4 6.6-6 6.6h-.8a6 6 0 0 1-6-6v-2.4a1.6 1.6 0 0 1 3.2 0v1.8"/>',
    "shield": '<path d="M12 3.2 18.8 6v6.1c0 4.8-6.8 8.7-6.8 8.7s-6.8-3.9-6.8-8.7V6L12 3.2Z"/><path d="M9.2 12.2l2 2 3.6-3.8"/>',
    "scissors": '<circle cx="6.2" cy="17.8" r="2.6"/><circle cx="17.8" cy="17.8" r="2.6"/><path d="M8 15.9 17.4 3.6M16 15.9 6.6 3.6"/>',
    "droplet": '<path d="M12 3.4s6 6.2 6 10.1a6 6 0 0 1-12 0c0-3.9 6-10.1 6-10.1Z"/><path d="M9.4 14.2a2.7 2.7 0 0 0 2.6 2.5"/>',
    "search": '<circle cx="10.6" cy="10.6" r="6.4"/><path d="M15.4 15.4 20.4 20.4"/>',
    "refresh": '<path d="M19.6 12a7.6 7.6 0 1 1-2.3-5.4"/><path d="M19.9 4.2v4.6h-4.6"/>',
    "paw": None,  # patte pleine, gérée à part
    "spark": '<path d="M12 4.2l1.6 4.2 4.2 1.6-4.2 1.6L12 15.8l-1.6-4.2L6.2 10l4.2-1.6L12 4.2Z"/>',
    "wave": '<path d="M4 12c1.5-4 3-4 4.5 0s3 4 4.5 0 3-4 4.5 0 3 4 4.5 0"/>',
}

PAW_PATHS = (
    '<ellipse cx="27.5" cy="37" rx="6.6" ry="9" transform="rotate(-22 27.5 37)"/>'
    '<ellipse cx="43" cy="29.5" rx="6.6" ry="9" transform="rotate(-7 43 29.5)"/>'
    '<ellipse cx="57" cy="29.5" rx="6.6" ry="9" transform="rotate(7 57 29.5)"/>'
    '<ellipse cx="72.5" cy="37" rx="6.6" ry="9" transform="rotate(22 72.5 37)"/>'
    '<ellipse cx="50" cy="61" rx="15" ry="13"/>'
)

EDUKISTO_MARK = (
    '<svg class="credit-mark" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
    '<path d="M32 3l5.2 18.2 10.8-5.2-5.2 10.8L61 32l-18.2 5.2 5.2 10.8-10.8-5.2L32 61l-5.2-18.2'
    '-10.8 5.2 5.2-10.8L3 32l18.2-5.2-5.2-10.8 10.8 5.2z" fill="currentColor"/>'
    '<path d="M32 32c-1.6-2-3-3.1-4.8-3.1a4.7 4.7 0 1 0 0 9.4c1.8 0 3.2-1.1 4.8-3.1 1.6 2 3 3.1 4.8 3.1'
    'a4.7 4.7 0 1 0 0-9.4c-1.8 0-3.2 1.1-4.8 3.1z" fill="none" stroke="var(--teal-deep)" stroke-width="2.2"/></svg>'
)


def ico(name, cls=""):
    c = ' class="%s"' % cls if cls else ""
    if name == "paw":
        return ('<svg%s viewBox="19 17 62 60" fill="currentColor" aria-hidden="true" focusable="false">%s</svg>'
                % (c, PAW_PATHS))
    return ('<svg%s viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>'
            % (c, ICONS[name]))


NAV = [
    ("comportement", "/comportement", "L'approche"),
    ("toilettage", "/toilettage", "Prestations"),
    ("tarifs", "/tarifs", "Tarifs"),
    ("faq", "/faq", "FAQ"),
]


def header(active):
    links = "".join(
        '        <li><a href="%s"%s>%s</a></li>\n'
        % (href, ' aria-current="page"' if key == active else "", label)
        for key, href, label in NAV
    )
    cta_cur = ' aria-current="page"' if active == "contact" else ""
    return """<a class="skip-link" href="#main">Aller au contenu</a>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/">
      <img class="brand-mark" src="/brand/embleme-256.png" alt="" width="256" height="256" fetchpriority="high" decoding="async">
      <span class="brand-text">
        <span class="brand-name"><span class="brand-la">La</span><span class="brand-script">Pawsitive</span><span class="brand-caps">Attitude</span></span>
        <span class="brand-sub">
          <span class="brand-by">by Amé</span>
          <span class="brand-baseline">Toilettage comportemental</span>
        </span>
      </span>
      <span class="sr-only"> - retour à l'accueil</span>
    </a>
    <nav class="nav" id="primary-nav" aria-label="Navigation principale">
      <ul>
%(links)s        <li><a class="cta" href="/contact"%(cta)s>Prendre rendez-vous</a></li>
      </ul>
    </nav>
    <button class="burger" type="button" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="primary-nav">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>
""" % {"links": links, "cta": cta_cur}


def footer():
    return """<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand">
        <div class="footer-lockup">
          <img class="footer-mark" src="/brand/embleme-256.png" alt="" width="256" height="256" loading="lazy" decoding="async">
          <div>
            <p class="footer-name"><span class="footer-la">La</span> Pawsitive <span class="footer-caps">Attitude</span></p>
            <p class="footer-by">by Amé</p>
          </div>
        </div>
        <p>Toilettage bien-être &amp; comportemental pour chiens, chats et petits compagnons, à Écaussinnes-d'Enghien. Un animal à la fois, le temps qu'il faut.</p>
      </div>
      <div class="footer-col">
        <h3>Le salon</h3>
        <ul>
          <li><a href="/comportement">L'approche comportementale</a></li>
          <li><a href="/toilettage">Les prestations</a></li>
          <li><a href="/tarifs">Tarifs</a></li>
          <li><a href="/faq">Questions fréquentes</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>Venir</h3>
        <ul>
          <li><a href="/contact">Prendre rendez-vous</a></li>
          <li><a href="tel:+32499382168">0499 38 21 68</a></li>
          <li><a href="mailto:patte.amelie@gmail.com">patte.amelie@gmail.com</a></li>
          <li><a href="https://www.google.com/maps/search/?api=1&amp;query=Rue+des+Digues+3,+7190+Ecaussinnes,+Belgique" target="_blank" rel="noopener">Rue des Digues 3, Écaussinnes-d'Enghien<span class="sr-only"> (nouvel onglet)</span></a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <p class="footer-legal">© <span id="year">2026</span> La Pawsitive Attitude by Amé - Amélie Patte, personne physique - Rue des Digues 3, 7190 Écaussinnes-d'Enghien - TVA BE 0827.539.266<br>
        <a href="/mentions-legales">Mentions légales</a> · <a href="/sitemap.xml">Plan du site</a></p>
      <a class="credit" href="https://edukisto.win" target="_blank" rel="noopener">
        %(edu)s
        <span>Site conçu avec soin par <strong>Edukisto</strong><span class="sr-only"> (nouvel onglet)</span></span>
      </a>
    </div>
  </div>
</footer>
""" % {"edu": EDUKISTO_MARK}


def head(title, desc, *, canonical="/", og_image="/img/og-image.jpg", jsonld="", extra=""):
    canon = '  <link rel="canonical" href="%s">\n' % canonical if canonical else ""
    ogurl = '  <meta property="og:url" content="%s">\n' % canonical if canonical else ""
    return """<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>%(title)s</title>
  <meta name="description" content="%(desc)s">
%(canon)s
  <meta name="theme-color" content="#15566A">
  <meta name="author" content="Amélie Patte">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="La Pawsitive Attitude by Amé">
  <meta property="og:locale" content="fr_BE">
  <meta property="og:title" content="%(title)s">
  <meta property="og:description" content="%(desc)s">
%(ogurl)s
  <meta property="og:image" content="%(og_image)s">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="La Pawsitive Attitude by Amé - toilettage comportemental à Écaussinnes-d'Enghien">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="%(title)s">
  <meta name="twitter:description" content="%(desc)s">
  <meta name="twitter:image" content="%(og_image)s">

  <link rel="icon" type="image/png" sizes="32x32" href="/brand/favicon-32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/brand/favicon-16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/brand/apple-touch-icon-180.png">
  <link rel="manifest" href="/site.webmanifest">

  <link rel="preload" href="/fonts/italianno.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/nunito.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/caveat.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/css/style.css?v=20261129">
  <script>
    document.documentElement.classList.add('js');
    window.setTimeout(function () {
      document.querySelectorAll('.reveal').forEach(function (el) { el.classList.add('visible'); });
    }, 2600);
  </script>
%(jsonld)s%(extra)s</head>
""" % {"title": title, "desc": desc, "canon": canon, "ogurl": ogurl,
       "og_image": og_image, "jsonld": jsonld, "extra": extra}


def page(path, *, title, desc, body, canonical="/", jsonld="", extra="", active=None):
    html = (head(title, desc, canonical=canonical, jsonld=jsonld, extra=extra)
            + '<body>\n\n'
            + header(active)
            + "\n<main id=\"main\">\n\n"
            + body
            + "\n\n</main>\n\n"
            + footer()
            + '\n<script src="/js/main.js?v=20261129"></script>\n</body>\n</html>\n')
    out = os.path.join(PUB, path)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("écrit :", path, len(html), "octets")


def ld(obj):
    import json
    return ('  <script type="application/ld+json">\n'
            + json.dumps(obj, ensure_ascii=False, indent=2)
            + "\n  </script>\n")


def breadcrumb(items):
    parts = []
    for label, href in items:
        if href:
            parts.append('<li><a href="%s">%s</a></li>' % (href, label))
        else:
            parts.append('<li><span aria-current="page">%s</span></li>' % label)
    return '<ol class="breadcrumb">%s</ol>' % "".join(parts)


def breadcrumb_ld(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name,
             **({"item": SITE + href} if href else {})}
            for i, (name, href) in enumerate(items)
        ],
    }


def cta_band(title="Prendre rendez-vous",
             text="Les places sont volontairement limitées : un animal à la fois, le temps qu'il faut. Un message ou un appel suffit pour réserver la vôtre.",
             eyebrow="Contact"):
    return """
  <section class="section section-teal section-contact grain" id="contact">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">%s</p>
        <h2>%s</h2>
        <p class="lead">%s</p>
      </div>
      <div class="btn-row">
        <a class="btn btn-light" href="tel:+32499382168">%s 0499 38 21 68</a>
        <a class="btn btn-ghost" href="mailto:patte.amelie@gmail.com?subject=Demande%%20de%%20rendez-vous">Écrire un e-mail</a>
        <a class="btn btn-ghost" href="/contact">Toutes les infos pratiques</a>
      </div>
    </div>
  </section>""" % (eyebrow, title, text, ico("phone"))

