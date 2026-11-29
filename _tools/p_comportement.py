# -*- coding: utf-8 -*-
from core import *

SIGNALS = [
    ("Se lécher le nez", "Un signe d'apaisement très courant : l'animal cherche à désamorcer une situation."),
    ("Bâiller", "Souvent pris pour de la fatigue - c'est aussi une façon de relâcher la tension."),
    ("Détourner la tête", "Il coupe le contact visuel pour prendre de la distance. On respecte ce retrait."),
    ("Reculer, baisser la tête", "Le corps se tasse, la queue descend : la peur monte d'un cran."),
    ("Se figer", "Immobilité totale, regard fixe. C'est le signal le plus sérieux : on s'arrête."),
]

signals_html = "".join(
    """
        <div class="signal reveal" data-delay="%d">
          <span class="signal-num">%02d</span>
          <h3>%s</h3>
          <p>%s</p>
        </div>""" % (i, i + 1, t, d) for i, (t, d) in enumerate(SIGNALS)
)

body = """
  <section class="page-hero">
    <div class="wrap">
%(bc)s
      <p class="eyebrow">L'approche</p>
      <h1>Le toilettage comportemental, concrètement</h1>
      <p class="lead">Ce n'est ni du dressage, ni de la patience forcée. C'est une méthode qui met l'animal en capacité d'accepter le soin - parce qu'il n'a plus de raison de le craindre.</p>
    </div>
  </section>

  <section class="section section-cream grain">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Qu'est-ce que c'est&nbsp;?</p>
        <h2>Une philosophie de vie, pas une technique de vente</h2>
      </div>
      <div class="grid-2 u-start">
        <div class="prose reveal">
          <p>Le toilettage comportemental consiste à appliquer les principes d'éducation et d'apprentissage en <strong>renforcement positif</strong> tout au long du toilettage, afin d'établir une relation de confiance avec votre chien ou votre chat.</p>
          <p>Que votre animal ait peur, qu'il soit agressif ou qu'il soit un vrai petit ange, l'objectif reste le même : <strong>récompenser les bons comportements</strong>. Pas de contrainte, pas de « il faut qu'il se laisse faire ». On avance par petits pas, et chaque pas accepté est valorisé.</p>
        </div>
        <div class="reveal" data-delay="1">
          <blockquote class="approach-quote u-mt-0">
            « Le bien-être et le respect de l'animal passent avant la beauté, car la santé peut être affectée à long terme. Certains problèmes de santé ou comportementaux seront même impossibles à réparer. <em>Il vaut mieux prévenir que guérir.</em> »
            <cite>Amélie Patte - formation Feel Dog</cite>
          </blockquote>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-cream" id="formations">
    <div class="wrap about-grid">
      <figure class="about-figure reveal">
        <div class="about-photo">
          <picture>
            <source srcset="/img/certificat.webp" type="image/webp">
            <img src="/img/certificat.jpg" alt="Amélie Patte tenant son certificat de compétences aux premiers secours canin et félin délivré par Humanimal" width="1000" height="1250" loading="lazy" decoding="async">
          </picture>
        </div>
        <figcaption>Certificat Humanimal - premiers secours canin &amp; félin, 14 h</figcaption>
      </figure>
      <div class="about-body reveal" data-delay="1">
        <p class="eyebrow">Formations &amp; certificats</p>
        <h2>Ce qui se passe si ça tourne mal</h2>
        <p class="lead">Un toilettage reste un soin. Savoir réagir vite fait partie du métier - et ça rassure autant que ça protège.</p>
        <p>En juin 2026, j'ai passé le <strong>certificat de compétences aux premiers secours canin et félin</strong> de Humanimal : 14 heures de formation en présentiel. Ça ne remplace pas un vétérinaire, mais ça permet de reconnaître vite un malaise, une détresse respiratoire, une plaie ou une réaction allergique - et d'agir sans perdre de temps.</p>
        <p>Le reste du temps, c'est l'observation qui travaille : un chien qui halète anormalement, une gencive qui change de couleur, un chat qui ne réagit plus. On arrête la séance, on vous appelle, on oriente si nécessaire.</p>
        <ul class="credentials">
          <li>%(check)s <span><strong>Toilettage comportemental</strong><br>Formation école Feel Dog</span></li>
          <li>%(check)s <span><strong>Premiers secours canin &amp; félin</strong><br>Certificat Humanimal - 14 h de formation</span></li>
          <li>%(check)s <span><strong>Renforcement positif</strong><br>Appliqué à chaque séance, sans exception</span></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section section-sky">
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
            <li>Laisser le chien, le chat ou le lapin libre de ses mouvements sur la table.</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-cream">
    <div class="wrap">
      <div class="sec-head reveal">
        <p class="eyebrow">Les signaux d'apaisement</p>
        <h2>Ce que dit un animal sur une table de toilettage</h2>
        <p class="lead">Un animal stressé essaie de se calmer avant de se défendre. Ces cinq signaux sont ceux qu'on observe le plus souvent - et ce qu'on en fait.</p>
      </div>
      <div class="signals">
%(signals)s
      </div>
      <p class="signals-note reveal">%(heart)s <span>Il a besoin de douceur et de patience - pas d'un animal « qui exagère ».</span></p>
    </div>
  </section>

  <section class="section section-sky">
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
                <p>Brossage, bain, séchage, coupe : par étapes courtes, avec des pauses et des récompenses. Si le seuil est atteint, on arrête et on reprend plus tard.</p>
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
          <h3>%(paw)s Chats et petits compagnons</h3>
          <p>Un chat n'obéit pas : il consent. Tout le travail consiste à obtenir ce consentement, sans le coincer ni le surprendre - et c'est encore plus vrai pour un lapin.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-sky">
    <div class="wrap wrap-narrow">
      <div class="sec-head center reveal">
        <p class="eyebrow">Nos limites, dites franchement</p>
        <h2>Il y a des jours où on ne fait pas tout</h2>
      </div>
      <div class="prose u-center reveal">
        <p>Un toilettage comportemental n'est pas une promesse de résultat immédiat. Si un animal arrive dans un état de stress qui ne redescend pas, la séance s'arrête : le forcer produirait exactement ce qu'on cherche à éviter.</p>
        <p>Dans certains cas, un travail préalable avec un vétérinaire comportementaliste ou un éducateur est nécessaire - je vous le dis plutôt que de vous faire payer une séance qui n'aurait pas de sens.</p>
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
    "heart": ico("heart"),
    "info": ico("info"),
    "signals": signals_html,
    "cta": cta_band(),
}

jsonld = ld(breadcrumb_ld([("Accueil", "/"), ("L'approche comportementale", "/comportement")])) + ld({
    "@context": "https://schema.org",
    "@type": "Service",
    "name": "Toilettage comportemental",
    "serviceType": "Toilettage comportemental pour chiens, chats et petits compagnons",
    "provider": {"@id": SITE + "/#salon"},
    "areaServed": "Écaussinnes-d'Enghien et alentours",
    "description": "Toilettage respectueux du rythme et des émotions de l'animal : renforcement positif, lecture des signaux d'apaisement, gestes proposés et récompensés, séances fractionnées.",
    "url": SITE + "/comportement",
})

page("comportement.html",
     title="Le toilettage comportemental - La Pawsitive Attitude by Amé, Écaussinnes",
     desc="Renforcement positif, lecture des signaux d'apaisement, gestes proposés et récompensés : la méthode de La Pawsitive Attitude, à Écaussinnes-d'Enghien.",
     body=body, canonical="/comportement", jsonld=jsonld, active="comportement")
