# Photos — inventaire, provenance, remplacement

## Statut

Deux **vraies photos** fournies par Amélie sont désormais en place (portrait avec certificat, stand). Les autres images sont des **illustrations** sous licence libre [Pexels](https://www.pexels.com/license/) : elles ne représentent aucun client du salon, et c'est écrit dans les mentions légales.

Priorité de remplacement : le salon, un toilettage en cours, un chat en séance, un avant/après.

## Photos réelles (fournies par Amélie)

| Fichier (`public/img/`) | Dimensions | Emplacement | Provenance |
|---|---|---|---|
| `amelie` | 1000 × 1250 | Section « La toiletteuse » (accueil) | Photo fournie — Amélie tenant son certificat Humanimal |
| `stand` | 1200 × 900 | Galerie (accueil) | Photo fournie — stand, table et roll-up |

Ces deux photos sont recadrées (4:5 et 4:3), converties en JPEG progressif et WebP. **Conserver les originaux** dans un dossier hors dépôt.

## Illustrations Pexels (à remplacer dès que possible)

| Fichier | Dimensions | Cadrage | Emplacement | Source |
|---|---|---|---|---|
| `hero-chien` | 1000 × 1250 | 4:5, visage centré haut | Héros de l'accueil | [32056701](https://www.pexels.com/photo/32056701/) |
| `salon` | 1200 × 900 | 4:3 | Carte « Chiens », galerie | [19145886](https://www.pexels.com/photo/19145886/) |
| `bain` | 1000 × 1250 | 4:5 | Galerie | [19145897](https://www.pexels.com/photo/19145897/) |
| `chat` | 1000 × 1250 | 4:5 | Carte « Chats », prestations, galerie | [40596471](https://www.pexels.com/photo/40596471/) |
| `chiot` | 1200 × 900 | 4:3 | Section « L'approche » (accueil + page approche), bandeau « Premiers pas » | [35418229](https://www.pexels.com/photo/35418229/) |
| `apres` | 1100 × 1375 | 4:5 | Galerie (grand format) | [37054203](https://www.pexels.com/photo/37054203/) |
| `bichon` | 1000 × 1000 | 1:1 | Carte « Petits compagnons », page prestations | [34471170](https://www.pexels.com/photo/34471170/) |
| `mains-chat` | 1000 × 1250 | 4:5 | Réserve (non utilisée actuellement) | [35656872](https://www.pexels.com/photo/35656872/) |
| `og-image` | 1200 × 630 | 1,91:1 | Partage social | Générée depuis `_tools/og.html` |

Chaque photo existe en **`.jpg`** (repli universel) et **`.webp`** (servi en priorité via `<picture>`). Les deux doivent rester alignés.

## Comment remplacer une photo

1. Recadrer au **même ratio** que le tableau (le CSS utilise `object-fit: cover`).
2. Exporter au **même nom**, en `.jpg` (qualité 84, progressif) et `.webp` (qualité 82).
3. Si les dimensions changent, mettre à jour les attributs `width` / `height` dans le HTML (anti-CLS).
4. Rien d'autre à toucher : ni le CSS, ni le JS.

```python
from PIL import Image, ImageOps
im = ImageOps.exif_transpose(Image.open("source.jpg")).convert("RGB")
# recadrage centré sur le sujet, puis redimensionnement au format cible
im.save("public/img/hero-chien.jpg", quality=84, optimize=True, progressive=True)
im.save("public/img/hero-chien.webp", quality=82, method=6)
```

## Photos encore à demander

| Priorité | Sujet | Pourquoi |
|---|---|---|
| 1 | **Le salon** (table, baignoire, lumière naturelle) | Montre l'espace calme, argument central |
| 2 | **Un toilettage en cours** (mains + animal) | Crédibilité du geste |
| 3 | **Un chat** en séance | Une seule illustration de chat ne suffit pas |
| 4 | **Un avant / après** | Très efficace en galerie |
| 5 | **Un lapin ou un cochon d'inde** | La page prestations en parle sans image dédiée |
| 6 | **Un chien de grand gabarit** | La grille tarifaire distingue trois gabarits |

À chaque photo : accord écrit du propriétaire de l'animal pour la publication sur le site et les réseaux. Un message suffit (« J'accepte que la photo de [animal] soit utilisée sur le site pawsitive-attitude.be »).

## Image de partage (`og-image.jpg`)

Générée depuis `_tools/og.html` (dans le dépôt de travail, hors publication) rendue en 1200 × 630 avec les vraies fontes. Pour la régénérer : ouvrir la page, capturer en 1200 × 630, enregistrer en JPEG qualité 88.
