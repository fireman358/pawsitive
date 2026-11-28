# Mise en production

Bascule de la maquette (`*.workers.dev`, `noindex`) vers le domaine définitif. À faire **avec** Amélie, jamais à sa place sur les aspects DNS.

## 1. Prérequis

- [ ] Contenu validé : adresse (3 ou 6), téléphone, prestations, tarifs (voir `CONTENUS-A-CONFIRMER.md`).
- [ ] Photos réelles fournies et intégrées (voir `PHOTOS.md`).
- [ ] Domaine choisi et **disponible** — `pawsitive-attitude.be` est un nom de travail.
- [ ] Compte Cloudflare : le Worker doit être dans le **même compte** que la zone DNS.
- [ ] Le domaine est enregistré au nom d'Amélie (pas de ton compte) : elle doit garder la main sur son bien.

## 2. Choisir le domaine

Vérifier sur [DNS Belgium](https://www.dnsbelgium.be/fr/whois) :

- `pawsitive-attitude.be` — le plus lisible, avec tiret.
- `pawsitiveattitude.be` — sans tiret, plus facile à dire au téléphone.
- `pawsitive.be` — plus court, mais probablement pris.
- `.com` en complément si le `.be` part ailleurs.

Un seul domaine principal. Les variantes sont redirigées en 301 (voir § 6).

## 3. Déployer le Worker (déjà possible en maquette)

```bash
npm install
npx wrangler login          # ouvre le navigateur, compte Cloudflare d'Amélie
npm run check               # wrangler deploy --dry-run : vérifie la config
npm run deploy              # publie sur <nom-du-worker>.<compte>.workers.dev
```

Le Worker `pawsitive` sert les fichiers de `public/` sans code serveur. La page 404 est `public/404.html` (`not_found_handling: 404-page`).

## 4. Attacher le domaine

Deux options, selon qui possède la zone DNS :

### A. Amélie a un compte Cloudflare (recommandé)

1. Elle crée le compte Cloudflare, y ajoute le domaine.
2. Elle t'invite comme **membre** du compte (rôle « Workers Admin »).
3. Dans le dashboard : Workers & Pages → `pawsitive` → Settings → Domains & Routes → **Add custom domain**. Cloudflare crée l'enregistrement et le certificat.
4. Ajouter `www` en custom domain également, avec une règle de redirection vers l'apex.

### B. Le domaine est encore chez le registrar (OVH, Combell…)

1. **Sauvegarder la zone DNS existante avant tout** (export des enregistrements).
2. Relever les `MX`, `SPF`, `DKIM`, `DMARC` : si un e-mail existe sur ce domaine, il tombe dès que les nameservers changent.
3. Changer les nameservers chez le registrar vers ceux de Cloudflare.
4. Attendre la propagation (quelques heures à 48 h), puis créer les enregistrements e-mail sauvegardés.
5. Attacher le custom domain au Worker.

> **Ne jamais changer les nameservers sans avoir sauvegardé les enregistrements e-mail.** C'est l'erreur classique qui coupe la boîte mail d'une cliente.

## 5. Retirer le `noindex` (à la validation seulement)

Quatre endroits :

1. `public/_headers` → supprimer la ligne `X-Robots-Tag: noindex, nofollow, noarchive`.
2. `public/robots.txt` → remplacer `Disallow: /` par :
   ```text
   User-agent: *
   Allow: /
   Sitemap: https://DOMAINE/sitemap.xml
   ```
3. Toutes les pages → `canonical`, `og:url`, `og:image`, `twitter:image` en **URL absolue** (chercher `href="/"` et `content="/img/og-image.jpg"`).
4. `public/sitemap.xml` → domaine définitif et dates `lastmod`.

Puis :

```bash
npm run deploy
curl -I https://DOMAINE/            # vérifier l'absence de X-Robots-Tag
curl https://DOMAINE/robots.txt
```

## 6. Redirections

`public/_redirects` gère déjà :

- `.html` → URL sans extension (301) ;
- les anciennes adresses probables (`/prestations`, `/prix`, `/rendez-vous`…).

Ajouter ici les éventuelles URLs d'un ancien site, d'une fiche Google ou d'un lien déjà imprimé sur une carte de visite. Pour `www` → apex, préférer une **Redirect Rule** Cloudflare (plus fiable qu'une règle `_redirects` pour un autre hostname).

## 7. E-mail

Si Amélie veut une adresse professionnelle (`contact@pawsitive-attitude.be`) plutôt que Gmail :

- Cloudflare Email Routing (gratuit, redirection vers sa boîte Gmail) suffit pour recevoir.
- Pour **envoyer** depuis ce domaine, il faut un vrai service (Google Workspace, OVH MX Plan, Proton…) : Email Routing ne fait que la réception.
- Si elle reste sur Gmail, garder `patte.amelie@gmail.com` partout et ne pas créer d'adresse fantôme.

## 8. Après la mise en ligne

- [ ] Search Console : valider le domaine, soumettre le sitemap.
- [ ] Bing Webmaster Tools : même chose (facultatif mais rapide).
- [ ] Fiche Google Business Profile : catégorie « Toilettage pour animaux », adresse, horaires, photos, lien.
- [ ] Vérifier le rendu sur un vrai téléphone (iOS Safari + Android Chrome).
- [ ] Vérifier l'aperçu de partage (WhatsApp, Facebook) avec l'URL définitive.
- [ ] Sauvegarder une copie du site (le dépôt Git suffit).
- [ ] Donner à Amélie les accès : dépôt GitHub, compte Cloudflare, registrar.

## 9. Coûts

| Poste | Coût |
|---|---|
| Worker Cloudflare (plan gratuit) | 0 € |
| Nom de domaine `.be` | ~ 15 € / an |
| Certificat TLS | inclus (Cloudflare) |
| Total récurrent | **~ 15 € / an** |

Aucun abonnement, aucune base de données, aucun CMS : le site est un ensemble de fichiers.
