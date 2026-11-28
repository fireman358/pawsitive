# -*- coding: utf-8 -*-
from core import *

body = """
  <section class="error-page">
    <div class="wrap-narrow">
      %(paw)s
      <p class="error-code">404</p>
      <h1>Cette page a filé</h1>
      <p class="lead u-center">Comme un chien qui profite d'une porte ouverte : la page que vous cherchez n'existe plus, ou son adresse a changé.</p>
      <div class="btn-row">
        <a class="btn" href="/">Retour à l'accueil %(arrow)s</a>
        <a class="btn btn-ghost" href="/contact">Prendre rendez-vous</a>
      </div>
      <p class="u-mt-xl"><a class="link-arrow" href="/toilettage">Voir les prestations %(arrow)s</a></p>
    </div>
  </section>
""" % {"paw": ico("paw", "paw-big"), "arrow": ico("arrow")}

page("404.html",
     title="Page introuvable — La Pawsitive Attitude by Amé",
     desc="La page demandée n'existe pas ou a été déplacée. Retour à l'accueil de La Pawsitive Attitude by Amé, toilettage comportemental à Écaussinnes.",
     body=body, canonical="/404")
