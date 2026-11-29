# Pawsitive Attitude by Amé - toilettage comportemental

Site vitrine statique de **Pawsitive Attitude by Amé** (Amélie Patte, personne physique, TVA **BE 0827.539.266**), déployé sur **Cloudflare Worker** (assets statiques servis depuis `public/`, pas Cloudflare Pages).

> **État : maquette de présentation.** Le site est volontairement en `noindex` et sans domaine attaché (voir `MISE-EN-PRODUCTION.md`). La mise en ligne se fait quand Amélie valide le contenu et les photos.
>
> **Prévisualisation :** <https://pawsitive.fireman358.workers.dev> (Worker `pawsitive`, compte Cloudflare `edukisto`). Pour republier : `npm run deploy`.

## Stack

- HTML / CSS / JS vanilla, aucun framework, aucun build.
- Fontes **auto-hébergées** dans `public/fonts/` (Fraunces, Nunito Sans, Caveat - SIL Open Font License) : aucun appel à Google Fonts, donc aucun transfert d'IP vers un tiers.
- Signe de marque : patte-coeur dessinée en SVG inline et déclinée en PNG dans `public/brand/` (favicons, icône PWA, image de partage).
- Six photographies réelles fournies par Amélie (atelier, portrait, sourire, stand, table, certificat) + illustrations sous licence libre Pexels pour le reste, identifiées comme telles dans les mentions légales (voir `PHOTOS.md`).
- `wrangler.jsonc` : Worker assets-only, `404-page`, **aucune route** en mode maquette.

## Structure

```text
public/
  index.html              accueil (héros, piliers, approche, prestations, toiletteuse, galerie, FAQ, contact)
  comportement.html       l'approche comportementale (méthode, déroulé, signaux, limites)
  toilettage.html         les prestations (chiens, chats, NAC, premiers pas)
  tarifs.html             grille compl?te (3 gabarits de chiens, options, chats, NAC)
  faq.html                questions fréquentes (FAQPage)
  contact.html            coordonnées, déroulé d'une réservation, accès
  mentions-legales.html   éditeur, hébergement, données, crédits
  404.html                page introuvable
  css/style.css           charte v1
  js/main.js              menu mobile, révélation, année
  brand/                  logo fourni, emblème détouré, favicons, icônes PWA
  fonts/                  woff2 auto-hébergés (Fraunces, Nunito, Italianno, Caveat)
  img/                    portrait d'Amélie, photo du stand, illustrations, og-image
  _headers                sécurité, cache, noindex maquette
  _redirects              URLs sans extension + anciennes adresses
  robots.txt, sitemap.xml, site.webmanifest
wrangler.jsonc
package.json
CHARTE.md                 charte graphique appliquée
PHOTOS.md                 liste des photos, provenance, format, emplacements
CONTENUS-A-CONFIRMER.md   ce qui doit être validé par Amélie (adresse, téléphone, tarifs…)
SEO.md                    état du SEO et passage en production
MISE-EN-PRODUCTION.md     bascule maquette → domaine (DNS, e-mail, routes)
```

**URLs publiques** : `/`, `/comportement`, `/toilettage`, `/tarifs`, `/faq`, `/contact`, `/mentions-legales` - sans extension. Les variantes `.html` sont redirigées en 301 par `_redirects`.

## Conventions de liens

- **Interne, ancre, `tel:`, `mailto:`** : même onglet (pas de `target="_blank"`).
- **Externe** (Google Maps, Edukisto) : nouvel onglet avec `target="_blank" rel="noopener"` et indication accessible `sr-only` « (nouvel onglet) ».
- Ne jamais ouvrir un lien interne dans un nouvel onglet : cela casse le bouton retour et gêne l'accessibilité.

## Développement

```bash
npm install
npm run dev        # http://127.0.0.1:8787
npm run check      # wrangler deploy --dry-run
npm run deploy     # publication sur le Worker
```

Un simple serveur statique suffit pour la relecture : `python -m http.server 8899 --directory public`.

## Maquette (état actuel)

- `public/_headers` envoie `X-Robots-Tag: noindex, nofollow, noarchive`.
- `public/robots.txt` : `Disallow: /`.
- Canoniques et OG **relatives** : elles fonctionnent sur n'importe quel domaine de démonstration.
- Pas de route dans `wrangler.jsonc` : `npm run deploy` publie sur `*.workers.dev`.
- Pour la présenter sur un domaine : attache une route dans le dashboard Cloudflare, et garde le `noindex` tant qu'Amélie n'a pas validé.

## Ce qui reste à faire côté cliente

1. **Photos réelles supplémentaires** (salon vide, chat en séance, avant/après, animaux clients avec accord écrit) - voir `PHOTOS.md`.
2. **Domaine** : `pawsitive-attitude.be` est un nom de travail, à confirmer sur DNS Belgium.
3. **Réseaux sociaux** : aucun lien Instagram/Facebook n'est affiché faute d'URL connue.
4. **Horaires** : le site indique « uniquement sur RDV », sans plage horaire.

Tranché et intégré : adresse **rue des Digues 3** (BCE + flyer), grille tarifaire complète du flyer, six vraies photos d'Amélie.

## Crédit

Site conçu et développé par [Edukisto](https://edukisto.win) - crédit discret en pied de page, avec le sceau Edukisto en SVG inline.
