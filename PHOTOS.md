# Photos — inventaire, provenance, remplacement

## Statut

Les photos actuelles sont des **images d'illustration** sous licence libre [Pexels](https://www.pexels.com/license/) (usage commercial autorisé, sans attribution obligatoire). Elles ne représentent **aucun client du salon** : c'est écrit noir sur blanc dans les mentions légales et c'est la seule manière honnête de lancer la maquette sans les vraies photos.

Elles doivent être remplacées par des photos du salon, d'Amélie et d'animaux **avec l'accord écrit de leurs propriétaires**.

## Fichiers

| Fichier (`public/img/`) | Dimensions | Cadrage | Emplacement | Source Pexels |
|---|---|---|---|---|
| `hero-chien` | 1000 × 1250 | 4:5, visage centré haut | Héros de l'accueil | [32056701](https://www.pexels.com/photo/32056701/) |
| `salon` | 1200 × 900 | 4:3 | Carte « Chiens », galerie | [19145886](https://www.pexels.com/photo/19145886/) |
| `bain` | 1000 × 1250 | 4:5 | Galerie | [19145897](https://www.pexels.com/photo/19145897/) |
| `chat` | 1000 × 1250 | 4:5 | Carte « Chats », galerie | [40596471](https://www.pexels.com/photo/40596471/) |
| `chiot` | 1200 × 900 | 4:3 | Section « L'approche », carte « Premiers pas » | [35418229](https://www.pexels.com/photo/35418229/) |
| `apres` | 1100 × 1375 | 4:5 | Galerie (grand format) | [37054203](https://www.pexels.com/photo/37054203/) |
| `bichon` | 1000 × 1000 | 1:1 | Galerie | [34471170](https://www.pexels.com/photo/34471170/) |
| `mains-chat` | 1000 × 1250 | 4:5 | Section « La toiletteuse » | [35656872](https://www.pexels.com/photo/35656872/) |
| `og-image` | 1200 × 630 | 1,91:1 | Partage social (Open Graph) | générée (voir plus bas) |

Chaque photo existe en **`.jpg`** (repli universel) et **`.webp`** (servi en priorité via `<picture>`). Les deux doivent rester alignés.

## Comment remplacer une photo

1. Recadrer au **même ratio** que le tableau ci-dessus (le CSS utilise `object-fit: cover`, un ratio différent change le cadrage perçu).
2. Exporter au **même nom**, en `.jpg` (qualité 84, progressif) et en `.webp` (qualité 82).
3. Si les dimensions changent, mettre à jour les attributs `width` / `height` dans le HTML : ils évitent les sauts de mise en page (CLS).
4. Rien d'autre à toucher : ni le CSS, ni le JS.

Commande type (Python + Pillow) :

```python
from PIL import Image, ImageOps
im = ImageOps.exif_transpose(Image.open("source.jpg")).convert("RGB")
# recadrage centré sur le sujet, puis redimensionnement au format cible
im.save("public/img/hero-chien.jpg", quality=84, optimize=True, progressive=True)
im.save("public/img/hero-chien.webp", quality=82, method=6)
```

## Photos à demander à Amélie

| Priorité | Sujet | Pourquoi |
|---|---|---|
| 1 | **Portrait d'Amélie** au salon (debout, bras croisés ou en train de travailler) | La section « La toiletteuse » utilise aujourd'hui un chat caressé : c'est la seule photo qui manque vraiment |
| 2 | **Le salon vide** (table, baignoire, lumière) | Montre l'espace calme, argument central de l'approche |
| 3 | **Un toilettage en cours** (mains + animal, visage hors cadre si le client préfère) | Crédibilité du geste |
| 4 | **Avant / après** sur un chien bien identifiable | Très efficace en galerie |
| 5 | **Un chat** en séance | Le site parle des chats, une seule photo de chat ne suffit pas |
| 6 | **Un chiot** à sa première visite | Illustre la page « Premiers pas » |

À chaque photo : accord écrit du propriétaire de l'animal pour la publication sur le site et les réseaux. Un modèle de message suffit (« J'accepte que la photo de [animal] soit utilisée sur le site pawsitive-attitude.be »).

## Image de partage (`og-image.jpg`)

Elle est générée à partir d'une page HTML de mise en page (`_tools/og.html` dans le dépôt de travail) rendue en 1200 × 630, avec les vraies fontes du site. Pour la régénérer : ouvrir la page, capturer en 1200 × 630, enregistrer en JPEG qualité 88.

Le texte doit rester lisible en petit format (aperçu WhatsApp / Facebook) : une seule accroche, pas de paragraphe.
