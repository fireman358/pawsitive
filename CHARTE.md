# Charte graphique — La Pawsitive Attitude by Amé

Charte **appliquée** dans `public/css/style.css`. Elle est calée sur les supports réels d'Amélie : le flyer tarifaire, le roll-up du stand, l'image de présentation Facebook et ses deux logos. Ces supports font foi — la première version du site (vert pin / terracotta) a été abandonnée dès qu'ils sont arrivés.

## 1. Signes de marque

| Signe | Fichier | Usage |
|---|---|---|
| Logo complet (patte bleu pâle, chat et chien au trait doré, bubbles) | `public/brand/logo-complet.png` | Impression, presse, supports papier |
| Logo « texte » (La Pawsitive ATTITUDE + ciseaux) | `public/brand/logo-texte.png` | Réseaux sociaux, déclinaisons |
| **Emblème** — chat et chien au trait, détourés en or | `public/brand/embleme.png` (+ `embleme-256.png`) | En-tête, pied de page, image de partage |
| Icône / favicon | `public/brand/favicon-16.png`, `favicon-32.png`, `icon-512.png`, `apple-touch-icon-180.png` | Le logo fourni, posé sur un carré blanc arrondi, bleu pâle légèrement assombri pour rester lisible en 16 px |

**Règle** : le logo d'Amélie n'est jamais redessiné ni déformé. L'en-tête du site reproduit le lockup **en texte HTML** (« La » en petites capitales, « Pawsitive » en script, « ATTITUDE » en capitales gravées) pour rester net à toutes les tailles ; c'est la seule entorse, validée par la cliente, et elle respecte la hiérarchie de son logo.

L'emblème a été détouré depuis `logo-patte.png` (filtre de teinte/saturation sur l'or), il est donc fidèle au trait d'origine.

## 2. Palette

Relevée sur les supports : `#15566A` (bleu des pilules du flyer), `#0E5A7B` (capitales du logo), `#046590` (fond de l'image « Qu'est-ce que le toilettage comportemental »), `#AB8F11` (script doré), `#D2E3ED` (patte bleu pâle), `#FDF8F2` (fond crème).

| Rôle | Token | Hex | Usage |
|---|---|---|---|
| Bleu pétrole | `--teal` | `#15566A` | Titres, boutons, bandeaux |
| Bleu de nuit | `--teal-deep` | `#0B3B4C` | Pied de page, section contact |
| Bleu adouci | `--teal-soft` | `#246B84` | Survols, aplats secondaires |
| Bleu océan | `--ocean` | `#046590` | Focus clavier, liens sur fond clair |
| Bleu pâle | `--sky` | `#E6EFF4` | Alternance de sections |
| Bleu pâle soutenu | `--sky-deep` | `#D2E3ED` | Cadres photo, badges |
| Ardoise | `--slate` | `#93AEBA` | Filets, libellés discrets |
| Crème | `--cream` | `#FDF8F2` | Fond principal |
| Ivoire | `--ivory` | `#FFFFFF` | Cartes, panneaux |
| Or | `--gold` | `#AB8F11` | Filets, icônes, puces |
| Or d'affichage | `--gold-display` | `#9E8310` | Grands titres en italique (H1) |
| Or texte | `--gold-text` | `#7A6410` | Sur-titres, liens, prix, signatures |
| Or clair | `--gold-light` | `#E3C878` | Texte et accents sur fond sombre |
| Encre | `--ink` | `#10262F` | Corps de texte |
| Encre douce | `--ink-soft` | `#4C6470` | Texte secondaire |

### Contrastes — règles

- Crème `#FDF8F2` sur bleu pétrole `#15566A` : **7,9:1** → boutons et titres sur fond sombre.
- Encre `#10262F` sur crème : **13,9:1**.
- Or `#AB8F11` sur crème : **2,9:1** → **décor uniquement** (filets, icônes, points de liste). Jamais pour un paragraphe.
- Or texte `#7A6410` sur crème : **5,4:1** → sur-titres, liens, prix, signatures.
- Or d'affichage `#9E8310` : **3,4:1** → réservé aux très grands caractères (H1 en italique, 40 px et plus).
- Or clair `#E3C878` sur bleu pétrole : **5,2:1** → libellés et accents sur fond sombre.
- Bleu pâle `#E6EFF4` sur bleu pétrole : **10:1**.
- Le doré ne sert jamais de couleur de texte courant : c'est la règle qui distingue un site soigné d'un site « luxe » illisible.

## 3. Typographie

| Rôle | Police | Réglages |
|---|---|---|
| Titres, prix, chiffres | **Fraunces** (variable 300–700) | 28–64 px, 400/500/600, interlettrage −0,015 em |
| Corps & interface | **Nunito Sans** (variable 400–700) | 16,5 px, interligne 1,72 |
| Wordmark, « by Amé », signatures | **Italianno** (400) | 20–82 px, en or |
| Annotations manuscrites (« Ma priorité ? », « Douceur, patience et confiance avant tout ») | **Caveat** (400–700) | 20–36 px, en or texte |

Quatre woff2 dans `public/fonts/`, sous-ensemble latin (accents français, `œ`, `€`, apostrophe typographique), `font-display: swap`. Aucun appel à Google Fonts.

Fraunces utilise des chiffres elzéviriens par défaut : `font-variant-numeric: lining-nums` est appliqué aux titres, aux prix et au code 404.

## 4. Motifs

- Photo du héros en **arche** (rayons 260 px), anneau doré décalé de 14 px, ombre interne légère.
- Portrait d'Amélie en « pierre tombale » (rayons 50 %/34 %) avec l'emblème en pastille.
- Bandeau des valeurs sur fond bleu pétrole, 4 pictogrammes au trait doré.
- Cartes ivoire, bordure 1 px bleu 12 %, rayon 26 px, élévation douce au survol.
- Boutons **pilule** (999 px) : plein bleu pétrole pour l'action principale, contour pour la secondaire.
- Puces de catégorie (tarifs) : pilules bleu pétrole, capitales espacées.
- Signal d'apaisement : carte à liseré doré en haut, numéro `01–05` en Fraunces.
- Grain de papier très léger sur les sections claires, jamais sur les photos.

## 5. À faire / à ne pas faire

| ✅ | ❌ |
|---|---|
| Logo d'Amélie, or `#AB8F11`, bleu `#15566A` | Vert pin / terracotta (première version, abandonnée) |
| Or **texte** `#7A6410` sous 20 px | Or clair en texte courant sur crème |
| Photos réelles (Amélie, stand) + illustrations annoncées | Photo de stock présentée comme un client |
| Italianno pour le script, Caveat pour les annotations | Deux scripts concurrents dans le même bloc |
| Fontes auto-hébergées | `@import` Google Fonts |
| Prix en or texte, alignés à droite | Prix en or clair sur fond clair |

## 6. Signature Edukisto

Le crédit « Site conçu avec soin par Edukisto » reprend l'étoile Edukisto en **monochrome** (`currentColor`, cœur évidé sur la couleur du fond), en sauge sur le pied de page bleu de nuit. Il reste discret (0,78 rem) et ne prend jamais l'or ni le bleu de la cliente.
