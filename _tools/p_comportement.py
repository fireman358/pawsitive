# -*- coding: utf-8 -*-
from core import *

body = """
  <section class="page-hero">
    <div class="wrap">
%(bc)s
      <p class="eyebrow">L'approche</p>
      <h1>Le toilettage comportemental, concrètement</h1>
      <p class="lead">Ce n'est ni du dressage, ni de la patience forcée. C'est une méthode qui met l'animal en capacité d'accepter le soin — parce qu'il n'a plus de raison de le craindre.</p>
    </div>
  </section>

  <section class="section section-cream grain">
    <div class="wrap">
      <div class="grid-2">
        <div class="panel reveal">
          <h3>%(x)s Ce que ce n'est pas</h3>
          <ul>
            <li>Attraper l'animal et tenir fermement « le temps que ça passe ».</li>
            <li>Un chronomètre à respecter coûte que coûte.</li>
            <li>« Il faut qu'il se laisse faire, sinon il gagnera. » Un animal n'a rien à gagner : il exprime une peur.</li>
            <li>Une tondeuse ou un bain imposés parce que la séance était prévue.</li>
          </ul>
        </div>
        <div class="panel panel-accent reveal" data-delay="1">
          <h3>%(check)s Ce que c'est</h3>
          <ul>
            <li>Lire les signaux avant qu'ils deviennent des problèmes.</li>
            <li>Proposer chaque geste, le récompenser, s'arrêter quand ça bloque.</li>
            <li>Fractionner : un peu aujourd'hui, le reste la prochaine fois.</li>
            <li>Laisser le chien ou le chat libre de ses mouvements sur la table.</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-sand">
    <div class="wrap">
      <div class="approach-grid">
        <div class="reveal">
          <div class="sec-head">
            <p class="eyebrow">Une séance, étape par étape</p>
            <h2>Comment ça se passe</h2>
            <p class="lead">Le déroulé s'adapte à chaque animal, mais le principe reste le même : rien ne commence avant qu'il soit prêt.</p>
          </div>
          <ol class="steps">
            <li class="step">
              <span class="step-num">01</span>
              <div>
                <h3>L'accueil</h3>
                <p>On entre, on renifle, on explore. Pas de table tout de suite : l'espace doit devenir un endroit connu avant d'être un lieu de soin.</p>
              </div>
            </li>
            <li class="step">
              <span class="step-num">02</span>
              <div>
                <h3>Le bilan</h3>
                <p>Vous me racontez son histoire : ses réactions, ses peurs, la dernière séance. Je regarde le pelage, les nœuds, la peau, les oreilles. On décide ensemble de ce qui est faisable aujourd'hui.</p>
              </div>
            </li>
            <li class="step">
              <span class="step-num">03</span>
              <div>
                <h3>Le soin</h3>
                <p>Brossage, bain, séchage, coupe : par étapes courtes, avec des pauses. Si le seuil est atteint, on arrête et on reprend plus tard — sans dramatiser.</p>
              </div>
            </li>
            <li class="step">
              <span class="step-num">04</span>
              <div>
                <h3>Le retour au calme</h3>
                <p>Un moment sans outil, des caresses, puis vous repartez avec ce qui a été fait, ce qui reste à faire, et comment l'accompagner chez vous.</p>
              </div>
            </li>
          </ol>
        </div>
        <div class="approach-photo reveal" data-delay="1">
          <div class="photo-frame ratio-4-5">
            <picture>
              <source srcset="/img/chiot.webp" type="image/webp">
              <img src="/img/chiot.jpg" alt="Un chiot tenu délicatement entre deux mains" width="1200" height="900" loading="lazy" decoding="async">
            </picture>
          </div>
          <blockquote class="approach-quote">
            « Un animal qui grogne prévient. Un animal qui ne dit plus rien s'est résigné. Le second est plus inquiétant que le premier. »
            <cite>Le principe de la maison</cite>
          </blockquote>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-cream">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Lire les signaux</p>
        <h2>Ce que dit un animal sur une table de toilettage</h2>
        <p class="lead">La plupart des « chiens difficiles » parlent en réalité très clairement. Voici ce qu'on regarde, et ce qu'on en fait.</p>
      </div>
      <div class="grid-3">
        <div class="panel reveal">
          <h3>Stress léger</h3>
          <p class="u-muted">Léchage de nez, bâillements, détournement du regard, patte levée.</p>
          <p class="u-mb-0"><strong>On ralentit</strong>, on parle doucement, on fait une pause.</p>
        </div>
        <div class="panel reveal" data-delay="1">
          <h3>Peur installée</h3>
          <p class="u-muted">Oreilles plaquées, queue basse ou rentrée, corps tassé, tremblements.</p>
          <p class="u-mb-0"><strong>On s'arrête.</strong> On ne passe pas au geste suivant « tant qu'on y est ».</p>
        </div>
        <div class="panel reveal" data-delay="2">
          <h3>Seuil atteint</h3>
          <p class="u-muted">Immobilité totale, regard fixe, grognement, tentative de fuite.</p>
          <p class="u-mb-0"><strong>Fin de la séance.</strong> On en reparle, et on revient autrement.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-sand">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Pour qui&nbsp;?</p>
        <h2>Les animaux qui en profitent le plus</h2>
      </div>
      <div class="grid-2">
        <div class="panel reveal">
          <h3>%(paw)s Les chiots</h3>
          <p>La première expérience pose les bases de toutes les autres. Un chiot qui découvre le salon sans contrainte devient, adulte, un chien qui se laisse toiletter.</p>
        </div>
        <div class="panel reveal" data-delay="1">
          <h3>%(paw)s Les animaux anxieux</h3>
          <p>Ceux qui tremblent, qui se figent, qui hurlent dès la porte. Ils demandent plus de temps, pas plus de fermeté.</p>
        </div>
        <div class="panel reveal" data-delay="2">
          <h3>%(paw)s Les animaux âgés</h3>
          <p>Moins souples, parfois douloureux, souvent fatigués. On adapte la position, la durée, et on évite les contorsions inutiles.</p>
        </div>
        <div class="panel reveal" data-delay="3">
          <h3>%(paw)s Les chats</h3>
          <p>Un chat n'obéit pas : il consent. Tout le travail consiste à obtenir ce consentement, sans le coincer ni le surprendre.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-cream">
    <div class="wrap wrap-narrow">
      <div class="sec-head reveal">
        <p class="eyebrow">Nos limites, dites franchement</p>
        <h2>Il y a des jours où on ne fait pas tout</h2>
      </div>
      <div class="prose reveal">
        <p>Un toilettage comportemental n'est pas une promesse de résultat immédiat. Si un animal arrive dans un état de stress qui ne redescend pas, la séance s'arrête : le forcer produirait exactement ce qu'on cherche à éviter.</p>
        <p>Dans certains cas, un travail préalable avec un vétérinaire comportementaliste ou un éducateur est nécessaire — je vous le dis plutôt que de vous faire payer une séance qui n'aurait pas de sens.</p>
      </div>
      <div class="callout reveal">
        %(info)s
        <div>
          <p><strong>Douleur, gêne, problème de peau&nbsp;?</strong> Le toilettage ne remplace pas un avis vétérinaire. Si je repère quelque chose d'anormal (otite, plaie, masse, peau irritée), je vous le signale et vous oriente.</p>
        </div>
      </div>
    </div>
  </section>
%(cta)s
""" % {
    "bc": breadcrumb([("Accueil", "/"), ("L'approche", None)]),
    "x": ico("x"),
    "check": ico("check"),
    "paw": ico("paw"),
    "info": ico("info"),
    "cta": cta_band(),
}

jsonld = ld(breadcrumb_ld([("Accueil", "/"), ("L'approche comportementale", "/comportement")])) + ld({
    "@context": "https://schema.org",
    "@type": "Service",
    "name": "Toilettage comportemental",
    "serviceType": "Toilettage comportemental pour chiens et chats",
    "provider": {"@id": SITE + "/#salon"},
    "areaServed": "Écaussinnes et alentours",
    "description": "Toilettage respectueux du rythme et des émotions de l'animal : observation des signaux, gestes proposés et récompensés, séances fractionnées.",
    "url": SITE + "/comportement",
})

page("comportement.html",
     title="Le toilettage comportemental — Pawsitive Attitude by Amé, Écaussinnes",
     desc="Pourquoi et comment toiletter sans contraindre : lire les signaux de stress, fractionner les gestes, respecter le seuil de l'animal. L'approche de Pawsitive Attitude à Écaussinnes.",
     body=body, canonical="/comportement", jsonld=jsonld, active="comportement")
