# Photos - inventaire, provenance, remplacement

## Statut

Six **vraies photos** fournies par Amélie sont en place (atelier, portrait, sourire, stand, chien sur table, certificat). Les autres sont des **illustrations** sous licence libre [Pexels](https://www.pexels.com/license/) : elles ne représentent aucun client du salon, et c'est écrit dans les mentions légales.

Règle : tout ce qui montre Amélie ou son travail utilise ses photos. Les illustrations ne servent plus qu'à couvrir ce qu'on n'a pas encore (un chat en séance, un lapin, un chiot).

## Photos réelles (fournies par Amélie)

| Fichier (`public/img/`) | Dimensions | Emplacement | Contenu |
|---|---|---|---|
| `atelier` | 1000 × 1250 | **Héros de l'accueil** | Amélie en train de toiletter un berger australien sur la table |
| `amelie` | 1000 × 1250 | Section « La toiletteuse » | Noir et blanc : Amélie tenant un petit chien blanc contre elle |
| `sourire` | 720 × 960 | Galerie (accueil) | Amélie souriante avec un chiot mouillé dans les bras |
| `table` | 800 × 640 | Carte « Chiens » (accueil) | Le berger australien debout sur la table de toilettage |
| `stand` | 1200 × 900 | Galerie (accueil) | Le stand : table, affiches, roll-up |
| `certificat` | 1000 × 1250 | Page « L'approche », section Formations | Amélie tenant son certificat Humanimal |

Ces photos sont recadrées (4:5, 3:4 ou 5:4), converties en JPEG progressif et WebP. **Conserver les originaux** : ils sont dans `_src/` (hors publication).

Les originaux disponibles : `_src/atelier.png` (1080 × 1920), `_src/calin.png` (1080 × 1920, noir et blanc), `_src/sourire.png` (1080 × 1080, avec bandes blanches - le contenu réel fait 607 × 1080), `_src/stand.png` (1536 × 2048), `_src/amelie.png` (portrait avec le certificat Humanimal, 1536 × 2048).

## Illustrations Pexels (à remplacer)

| Fichier | Dimensions | Emplacement | Source |
|---|---|---|---|
| `hero-chien` | 1000 × 1250 | Page prestations, bloc « Chiens » | [32056701](https://www.pexels.com/photo/32056701/) |
| `bain` | 1000 × 1250 | Galerie (accueil) | [19145897](https://www.pexels.com/photo/19145897/) |
| `chat` | 1000 × 1250 | Carte « Chats », page prestations, galerie | [40596471](https://www.pexels.com/photo/40596471/) |
| `chiot` | 1200 × 900 | Section « L'approche », bandeau « Premiers pas » | [35418229](https://www.pexels.com/photo/35418229/) |
| `apres` | 1100 × 1375 | Galerie (accueil) | [37054203](https://www.pexels.com/photo/37054203/) |
| `nac` | 1000 × 1000 | Carte « Petits compagnons » (accueil + page prestations) | [4383756](https://www.pexels.com/photo/a-guinea-pig-on-a-hand-4383756/) - cochon d'inde tenu dans une main (source : `_src/pexels-nac-4383756.jpg`) |
| `og-image` | 1200 × 630 | Partage social | Générée depuis `_tools/og.html` |

Chaque photo existe en **`.jpg`** (repli universel) et **`.webp`** (servi en priorité via `<picture>`). Les deux doivent rester alignés.

## Comment remplacer une photo

1. Recadrer au **même ratio** (le CSS utilise `object-fit: cover`).
2. Exporter au **même nom**, en `.jpg` (qualité 84, progressif) et `.webp` (qualité 82).
3. Si les dimensions changent, mettre à jour les attributs `width` / `height` dans le HTML (anti-CLS).
4. Rien d'autre à toucher : ni le CSS, ni le JS.

```python
from PIL import Image, ImageOps
im = ImageOps.exif_transpose(Image.open("source.jpg")).convert("RGB")
# recadrage, puis redimensionnement au format cible
im.save("public/img/atelier.jpg", quality=85, optimize=True, progressive=True)
im.save("public/img/atelier.webp", quality=82, method=6)
```

## Photos encore à demander

| Priorité | Sujet | Pourquoi |
|---|---|---|
| 1 | **Le salon vide** (table, baignoire, lumière naturelle) | Montre l'espace calme, argument central |
| 2 | **Un chat** en séance | Le site parle beaucoup des chats, sans photo réelle |
| 3 | **Un lapin ou un cochon d'inde** | La page prestations en parle sans image dédiée |
| 4 | **Un avant / après** | Très efficace en galerie |
| 5 | **Un chien de grand gabarit** | La grille tarifaire distingue trois gabarits |


À chaque photo : accord écrit du propriétaire de l'animal pour la publication sur le site et les réseaux. Un message suffit.

## Image de partage (`og-image.jpg`)

Générée depuis `_tools/og.html` (dépôt de travail, hors publication) rendue en 1200 × 630 avec les vraies fontes. Pour la régénérer : ouvrir la page, capturer en 1200 × 630, enregistrer en JPEG qualité 88.
