# Charte graphique — Pawsitive Attitude by Amé

Charte **appliquée** dans `public/css/style.css`. Elle part d'une contrainte simple : un salon de toilettage comportemental doit inspirer le calme et la confiance, pas l'excitation du commerce de détail.

## 1. Signes de marque

| Signe | Fichier | Usage |
|---|---|---|
| Patte-cœur (coussinet en cœur, quatre doigts) | SVG inline (`#paw`) + `public/brand/paw-heart-1024.png` | En-tête, pied de page, favicon, héros, filigranes |
| Sceau circulaire (anneau crème sur pin, patte-cœur or) | `public/brand/seal-1024.png` | Image de partage, impressions, kit papier |
| Lockup typographique | HTML + CSS | `Pawsitive Attitude` en Fraunces, `by Amé` en Caveat, baseline en Nunito capitales |

Le signe a été dessiné pour ce site : il n'existe pas de logo fourni par la cliente. **Si Amélie possède un logo, il remplace la patte-cœur** — il suffit de changer le `symbol` et les PNG de `brand/`.

## 2. Palette

| Rôle | Token | Hex | Usage |
|---|---|---|---|
| Pin profond | `--pine` | `#1E3A32` | Titres, boutons, bandeau des piliers |
| Pin de nuit | `--pine-deep` | `#142B25` | Pied de page, section contact |
| Pin adouci | `--pine-soft` | `#2C4C41` | Survols, aplats secondaires |
| Sauge | `--sage` | `#8FA79A` | Filets, icônes discrètes |
| Sauge claire | `--sage-light` | `#DCE4DA` | Séparateurs, fonds doux |
| Crème | `--cream` | `#F7F2E8` | Fond principal |
| Sable | `--sand` | `#EEE3D0` | Alternance de sections, encadrés |
| Sable profond | `--sand-deep` | `#E2D3B8` | Cadres photo en attente de chargement |
| Ivoire | `--ivory` | `#FFFCF5` | Cartes, panneaux |
| Terracotta | `--terracotta` | `#C2704E` | Accents, icônes, filets décoratifs |
| Terracotta texte | `--terracotta-deep` | `#9C4F2C` | Sur-titres, liens, prix, numéros d'étape |
| Ocre | `--ochre` | `#D9A45B` | Accents sur fond sombre |
| Encre | `--ink` | `#221F1B` | Corps de texte |
| Encre douce | `--ink-soft` | `#5C5347` | Texte secondaire |

### Contrastes — règles

- Corps : encre `#221F1B` sur crème `#F7F2E8` ≈ **13,6:1**.
- Terracotta `#C2704E` sur ivoire : **3,6:1** → **jamais** pour du texte courant. Réservé aux filets, icônes, pointillés.
- Terracotta texte `#9C4F2C` sur ivoire : **5,8:1** → sur-titres, liens, libellés.
- Ocre `#D9A45B` sur pin `#1E3A32` : **5,5:1** → OK sur fond sombre.
- Sauge `#8FA79A` sur pin : **4,8:1** → OK pour du texte secondaire sur fond sombre.
- Boutons : crème sur pin = **12:1** ; crème sur terracotta texte = **5,8:1**.

## 3. Typographie

| Rôle | Police | Réglages |
|---|---|---|
| Titres, chiffres, prix | **Fraunces** (variable 300–700) | 28–64 px, 400/500/600, interlettrage −0,015 em |
| Corps & interface | **Nunito Sans** (variable 400–700) | 16,5 px, interligne 1,72 |
| Signature, « by Amé », mots manuscrits | **Caveat** (400–700) | 20–34 px, en terracotta texte ou ocre |

Les trois woff2 sont dans `public/fonts/` en sous-ensemble latin (couvre accents français, `œ`, `€`, apostrophe typographique) avec `font-display: swap`. Aucun appel à Google Fonts.

Fraunces utilise par défaut des **chiffres elzéviriens** : `font-variant-numeric: lining-nums` est appliqué aux titres, au code 404 et aux prix pour garder des hauteurs alignées.

## 4. Motifs

- Photo du héros en **arche** (rayons 260 px en haut), avec un anneau ocre décalé de 14 px et une légère ombre interne.
- Portrait ovale « pierre tombale » dans la section toiletteuse (rayons 50 %/34 %).
- Cartes ivoire, bordure 1 px encre 10 %, rayon 26 px, élévation douce au survol (translation −5 px).
- Boutons **pilule** (rayon 999 px) : pin plein pour l'action principale, contour pin pour la secondaire.
- Séparateurs à filet fin + patte-cœur centrée.
- Grain de papier très léger (`feTurbulence` en data URI, opacité 5,5 %) sur les sections claires, jamais sur les photos.
- Numéros d'étape `01 / 02 / 03` en Fraunces terracotta, filet au-dessus.

## 5. À faire / à ne pas faire

| ✅ | ❌ |
|---|---|
| Patte-cœur réelle, pin + crème, terracotta en accent | Cœur « love » générique, rose bonbon, pattes clipart |
| Photos d'animaux en gros plan, lumière douce | Photos de stock avec logo ou filigrane |
| Fraunces pour les titres, Nunito pour le texte courant | Comic Sans, Poppins, Montserrat |
| Terracotta **texte** pour les petites tailles | Terracotta clair `#C2704E` en texte 15 px |
| Fontes auto-hébergées | `@import` Google Fonts |
| Photos annoncées comme illustrations | Photo de stock présentée comme un client |

## 6. Signature Edukisto

Le crédit « Site conçu avec soin par Edukisto » reprend l'étoile de la marque Edukisto en **monochrome** (`currentColor`), avec le cœur intérieur évidé sur la couleur du fond. Règle : le crédit reste discret (0,78 rem, gris sauge), ne prend jamais la couleur d'accent du site et ne concurrence pas la marque de la cliente.
