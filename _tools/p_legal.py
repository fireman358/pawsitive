# -*- coding: utf-8 -*-
from core import *

body = """
  <section class="page-hero">
    <div class="wrap">
%(bc)s
      <p class="eyebrow">Informations légales</p>
      <h1>Mentions légales</h1>
      <p class="lead">Éditeur du site, hébergement, données personnelles et crédits. Dernière mise à jour&nbsp;: 28 novembre 2026.</p>
    </div>
  </section>

  <section class="section section-cream grain">
    <div class="wrap wrap-narrow">
      <div class="prose reveal">

        <h2>Éditeur du site</h2>
        <p>Le site <strong>pawsitive-attitude.be</strong> est édité par&nbsp;:</p>
        <ul>
          <li><strong>Amélie Patte</strong>, personne physique exerçant sous le nom commercial «&nbsp;La Pawsitive Attitude by Amé&nbsp;».</li>
          <li>Siège d'exploitation&nbsp;: rue des Digues 3, 7190 Écaussinnes-d'Enghien, Belgique.</li>
          <li>Numéro d'entreprise (TVA)&nbsp;: <strong>BE 0827.539.266</strong>.</li>
          <li>Téléphone&nbsp;: <a href="tel:+32499382168">0499 38 21 68</a> - e-mail&nbsp;: <a href="mailto:patte.amelie@gmail.com">patte.amelie@gmail.com</a>.</li>
          <li>Activité&nbsp;: toilettage comportemental pour chiens et chats (code NACE 96.99301 - toilettage d'animaux domestiques).</li>
        </ul>
        <p>Le numéro d'entreprise et l'adresse d'exploitation peuvent être vérifiés dans la Banque-Carrefour des Entreprises&nbsp;: <a href="https://kbopub.economie.fgov.be/kbopub/toonondernemingps.html?lang=fr&amp;ondernemingsnummer=827539266" target="_blank" rel="noopener">consultation BCE<span class="sr-only"> (nouvel onglet)</span></a>.</p>

        <h2>Hébergement</h2>
        <p>Le site est hébergé par <strong>Cloudflare, Inc.</strong>, 101 Townsend Street, San Francisco, CA 94107, États-Unis - <a href="https://www.cloudflare.com" target="_blank" rel="noopener">cloudflare.com<span class="sr-only"> (nouvel onglet)</span></a>. Le site est un ensemble de fichiers statiques servis par le réseau de Cloudflare.</p>

        <h2>Propriété intellectuelle</h2>
        <p>Les textes, la charte graphique, les illustrations et les photographies présentes sur ce site sont protégés. Toute reproduction ou réutilisation, même partielle, sans autorisation écrite est interdite.</p>
        <p>La marque «&nbsp;La Pawsitive Attitude by Amé&nbsp;», le logo (patte, chat et chien au trait) et la signature sont des signes distinctifs de l'éditeur.</p>

        <h2>Données personnelles</h2>
        <p>Ce site ne dépose <strong>aucun cookie</strong> publicitaire ou de mesure d'audience, n'utilise aucun outil de suivi tiers et ne contient <strong>aucun formulaire</strong> de collecte de données.</p>
        <p>Lorsque vous écrivez à l'adresse e-mail indiquée ou appelez le numéro affiché, les informations transmises (nom, coordonnées, informations sur l'animal) servent uniquement à répondre à votre demande et à organiser le rendez-vous. Elles ne sont ni vendues, ni cédées, ni utilisées à d'autres fins.</p>
        <p>Conformément au règlement (UE) 2016/679 (RGPD) et à la loi belge du 30 juillet 2018, vous pouvez demander l'accès, la rectification ou la suppression de ces données en écrivant à <a href="mailto:patte.amelie@gmail.com">patte.amelie@gmail.com</a>. Les demandes sont traitées dans un délai d'un mois.</p>
        <p>Conservation&nbsp;: les échanges sont conservés le temps nécessaire au suivi de la relation commerciale et aux obligations comptables, puis supprimés.</p>

        <h2>Cookies</h2>
        <p>Aucun cookie n'est placé sur votre appareil par ce site. Si un jour des statistiques de fréquentation sont ajoutées, elles seront configurées pour être anonymes et cette page sera mise à jour.</p>

        <h2>Liens externes</h2>
        <p>Le site contient des liens vers Google Maps, Instagram ou d'autres sites. L'éditeur n'exerce aucun contrôle sur leur contenu et décline toute responsabilité quant à leurs pratiques, notamment en matière de données personnelles.</p>

        <h2>Responsabilité</h2>
        <p>Les informations publiées (prestations, déroulé des séances, conseils d'entretien) sont fournies à titre indicatif et ne remplacent pas un avis vétérinaire. Le toilettage ne constitue pas un acte de soin médical.</p>
        <p>Les photographies d'illustration ne représentent pas nécessairement des animaux clients du salon.</p>

        <h2>Litiges &amp; médiation</h2>
        <p>En cas de désaccord, une solution amiable sera toujours recherchée en priorité. À défaut, le consommateur peut s'adresser au <strong>Service de Médiation pour le Consommateur</strong>&nbsp;: <a href="https://www.mediationconsommateur.be" target="_blank" rel="noopener">mediationconsommateur.be<span class="sr-only"> (nouvel onglet)</span></a> - North Gate II, Boulevard du Roi Albert II 8, 1000 Bruxelles.</p>
        <p>Le droit belge est applicable. Les tribunaux de l'arrondissement de Charleroi sont compétents à défaut d'accord.</p>

        <h2>Crédits</h2>
        <ul>
          <li><strong>Photographies</strong>&nbsp;: le portrait d'Amélie Patte et la photo du stand sont fournis par l'éditrice. Les autres images (bain, salon, animaux) sont des illustrations sous licence libre <a href="https://www.pexels.com/license/" target="_blank" rel="noopener">Pexels<span class="sr-only"> (nouvel onglet)</span></a>, à remplacer par des photos réelles du salon.</li>
          <li><strong>Logo</strong>&nbsp;: création d'Amélie Patte, reproduit sans modification.</li>
          <li><strong>Typographies</strong>&nbsp;: Fraunces, Nunito Sans, Italianno et Caveat, sous licence SIL Open Font License, auto-hébergées.</li>
          <li><strong>Conception et développement</strong>&nbsp;: <a href="https://edukisto.win" target="_blank" rel="noopener">Edukisto<span class="sr-only"> (nouvel onglet)</span></a>.</li>
        </ul>

      </div>
    </div>
  </section>
""" % {"bc": breadcrumb([("Accueil", "/"), ("Mentions légales", None)])}

jsonld = ld(breadcrumb_ld([("Accueil", "/"), ("Mentions légales", "/mentions-legales")]))

page("mentions-legales.html",
     title="Mentions légales - La Pawsitive Attitude by Amé",
     desc="Éditeur, hébergement, propriété intellectuelle, données personnelles, cookies, médiation et crédits du site La Pawsitive Attitude by Amé.",
     body=body, canonical="/mentions-legales", jsonld=jsonld)
