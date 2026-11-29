# SEO - état des lieux et passage en production

## Principe

Le site est une **maquette** : il est en `noindex` volontaire. Tout le travail SEO est en place mais **désactivé** jusqu'à la validation de la cliente et l'attachement du domaine. Objectif : ne pas créer de doublon avec une éventuelle fiche Google Business ou un ancien site.

## Ce qui est en place

### Pages et métadonnées

| URL | `<title>` | Description | H1 |
|---|---|---|---|
| `/` | La Pawsitive Attitude by Amé - toilettage comportemental à Écaussinnes | 162 car. | Le toilettage, du côté de l'animal. |
| `/comportement` | Le toilettage comportemental - Pawsitive Attitude by Amé, Écaussinnes | oui | Le toilettage comportemental, concrètement |
| `/toilettage` | Prestations de toilettage chien et chat - Pawsitive Attitude, Écaussinnes | oui | Du bain à la coupe, sans forcer |
| `/tarifs` | Tarifs de toilettage - Pawsitive Attitude by Amé, Écaussinnes | oui | Un tarif annoncé avant la séance |
| `/faq` | Questions fréquentes sur le toilettage - Pawsitive Attitude, Écaussinnes | oui | Ce qu'on me demande le plus souvent |
| `/contact` | Contact & rendez-vous - Pawsitive Attitude by Amé, Écaussinnes | oui | Prendre rendez-vous |
| `/mentions-legales` | Mentions légales - Pawsitive Attitude by Amé | oui | Mentions légales |

- **Un seul H1 par page**, hiérarchie H2/H3 respectée.
- Fil d'Ariane visible + `BreadcrumbList` sur toutes les pages intérieures.
- Canonical relative (`/`, `/tarifs`…) : elle suivra le domaine de déploiement.

### Données structurées (JSON-LD)

| Page | Types |
|---|---|
| `/` | `HealthAndBeautyBusiness` (nom, adresse, téléphone, e-mail, TVA, zone desservie, `makesOffer`) + `WebSite` |
| `/comportement` | `Service` + `BreadcrumbList` |
| `/toilettage` | `ItemList` de `Service` + `BreadcrumbList` |
| `/tarifs` | `OfferCatalog` + `BreadcrumbList` |
| `/faq` | `FAQPage` (14 questions) + `BreadcrumbList` |
| `/contact` | `ContactPage` + `BreadcrumbList` |
| `/mentions-legales` | `BreadcrumbList` |

`HealthAndBeautyBusiness` est le type schema.org le plus proche d'un salon de toilettage (il n'existe pas de `PetGroomer` dans le vocabulaire de base). Le NACE `96.99301` figure dans les mentions légales, ce qui aide les annuaires et les moteurs à classer l'activité.

### Maillage interne

- En-tête : 4 liens (L'approche, Prestations, Tarifs, FAQ) + un seul CTA « Prendre rendez-vous » vers `/contact` sur toutes les pages (avec `aria-current="page"` sur `/contact`) - pas de double lien vers la même page.
- Pied de page : 4 liens « salon », 4 liens « venir », mentions légales.
- Accueil → une carte par prestation vers `/toilettage#chiens|#chats|#chiots`, un lien vers `/tarifs`, un vers `/comportement`, un vers `/faq`.
- Chaque page intérieure se termine par un bloc CTA vers `/contact`.
- Ancres stables : `#approche`, `#prestations`, `#amelie`, `#galerie`, `#questions`, `#contact`, `#chiens`, `#chats`, `#chiots`.

### Technique

- Fontes auto-hébergées + `preload`, aucun tiers (pas de Google Fonts, pas d'analytics).
- Images en `<picture>` WebP + JPEG, `width`/`height` renseignés, `loading="lazy"` sous la ligne de flottaison, `fetchpriority="high"` sur la photo du héros.
- CSS et JS uniques, minifiables, versionnés par `?v=20261129` (même version pour les deux).
- `sitemap.xml` (7 URLs) et `robots.txt`.
- HTML sémantique, `aria-label` sur les navigations, `skip-link`, focus visible.

## Ce qui manque pour être indexable

1. **Un domaine définitif.** (`pawsitive-attitude.be` est un nom de travail.)
2. **Retirer le `noindex`** : `_headers` (`X-Robots-Tag`) et `robots.txt` (`Disallow: /`).
3. **Passer les canonical et OG en absolu** (`https://…`) et adapter `sitemap.xml`.
4. **Mettre à jour les données BCE** si l'adresse change (voir `CONTENUS-A-CONFIRMER.md`).
5. **Fiche Google Business Profile** : c'est le premier levier pour un commerce local. Nom, catégorie « Toiletteur pour animaux », adresse, horaires, photos réelles, lien vers le site. À créer par Amélie (ou avec elle) - le site ne peut pas le faire à sa place.
6. **Search Console** : valider le domaine, soumettre `sitemap.xml`.

## Mots-clés visés (naturellement, sans sur-optimisation)

- « toilettage chien Écaussinnes »
- « toiletteur Écaussinnes »
- « toilettage chat Écaussinnes »
- « toilettage comportemental Belgique »
- « toilettage chien anxieux »

Les prix (35 ? 75 ?) sont d?sormais dans la description de `/tarifs` : c'est la requ?te la plus fr?quente en local. Les trois premiers mots-cl?s sont dans les titres, H1 et descriptions. Les deux suivants structurent `/comportement` et la FAQ. Aucune répétition artificielle : le contenu reste écrit pour un humain.

## Suivi

Aucun outil de mesure n'est installé, volontairement. Si Amélie veut des statistiques, la seule option cohérente avec la charte est **Cloudflare Web Analytics** (sans cookie, sans bannière) : ajouter le beacon dans le pied de page et élargir `script-src` / `connect-src` dans `_headers` en conséquence.
