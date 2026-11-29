# Contenus à confirmer avant mise en ligne

Ce qui est **vérifié**, ce qui vient des supports fournis, et ce qui reste à trancher avec Amélie. Le site reste en `noindex` tant que les points ouverts ne sont pas réglés.

## 1. Identité & BCE - vérifié le 28/11/2026

Source : [BCE Public Search](https://kbopub.economie.fgov.be/kbopub/toonondernemingps.html?lang=fr&ondernemingsnummer=827539266) (SPF Économie) + flyer tarifaire fourni.

| Donnée | Valeur | Statut |
|---|---|---|
| Numéro d'entreprise | **0827.539.266** | ✅ confirmé (BCE) |
| Dénomination | **Patte, Amélie** | ✅ confirmé (BCE) |
| Type d'entité | Personne physique | ✅ |
| Début d'activité | 22/09/2022 | ✅ |
| Assujettissement TVA | depuis le 01/11/2022 | ✅ |
| Unité d'établissement | 2.337.039.509 - Amélie Patte | ✅ |
| **Adresse** | **Rue des Digues 3 - 7190 Écaussinnes-d'Enghien** | ✅ **tranché** |
| Activité | 96.99301 - toilettage d'animaux domestiques | ✅ |
| Activité secondaire | 47.990 - autres commerces de détail hors magasin (depuis 01/09/2023 ; la BCE ne reprend plus l'ancien 47.781) | ✅ (héritage, non utilisé) |

### Adresse : le dossier est clos

- La BCE indique **« Rue des Digues 3, 7190 Écaussinnes »**.
- Le **flyer tarifaire d'Amélie** indique **« RUE DES DIGUES 3, ECAUSSINNES D'ENGHIEN »**.
- Le brief initial disait « 6 » : c'était une erreur de saisie. Le site publie le **3**, avec la mention **Écaussinnes-d'Enghien** (qui est le nom local et celui de ses supports), code postal 7190.

### Nom de la marque

Les supports d'Amélie écrivent **« La Pawsitive Attitude by Amé »** (avec l'article). Le site a été aligné sur cette graphie partout : titre, JSON-LD, en-tête, pied de page, mentions légales. « Pawsitive Attitude » reste en `alternateName` pour les recherches sans article.

### Téléphone & e-mail - confirmés

- **0499 38 21 68** : présent sur le flyer (`0499/38.21.68`), le roll-up et le brief ✅.
- **patte.amelie@gmail.com** ✅ (brief).
- Le numéro 067 77 10 56 vu sur Pagesdor est antérieur : non repris.

### Encore inconnu

- **Horaires** : ❌ le site dit « uniquement sur RDV », sans plage horaire. À fournir si Amélie veut afficher des jours.
- **Réseaux sociaux** : ❌ le flyer montre les logos Facebook et Instagram, mais **aucune URL** n'a été fournie. Rien n'est affiché sur le site - un lien mort serait pire que pas de lien. Dès qu'on a les deux handles, on ajoute les liens en pied de page et dans le `sameAs` du JSON-LD.
- **Domaine** : `pawsitive-attitude.be` est un **nom de travail**. À vérifier auprès de DNS Belgium.

## 2. Tarifs - intÉgrés depuis le flyer

Les prix du flyer ont été saisis **à l'identique** sur `/tarifs`, en trois cartes (petit / moyen / grand chien) plus options, chats et NAC.

| Élément | Source | Statut |
|---|---|---|
| Grille chiens (3 gabarits) | Flyer, page 1 | ✅ intégrée |
| Options & suppléments | Flyer, encadré | ✅ intégrée |
| Chats (5 lignes) | Flyer | ✅ intégrée |
| Lapins & cochons d'inde (5 lignes) | Flyer | ✅ intégrée |
| « + 15 € au-delà de 1 h 30 » | Flyer | ✅ intégrée |
| « 5 € jusqu'à 15 km » (domicile) | Flyer (bandeau) | ✅ intégrée |

**À vérifier avec Amélie :**
1. ✅ **TTC résolu** : « Tous les prix s'entendent TTC » sur `/tarifs` + `valueAddedTaxIncluded: true` dans le JSON-LD. Reste à confirmer avec Amélie que les montants sont toujours d'actualité.
2. Le mot **« débourage »** (grand chien) est repris tel quel du flyer. Est-ce bien le terme voulu (dépoilage / dématage) ?
3. La mention manuscrite « Offert si prise de rendez-vous pour l'année » sur le flyer n'a pas été reprise : elle est ambiguë. À clarifier ou à supprimer.
4. Faut-il afficher un **supplément week-end** ou des **conditions d'annulation** ?
5. Le tarif « soins spécifiques 10 à 19 € » apparaît à la fois dans les options et dans les cartes : c'est bien le même prix, mais la fourchette varie selon le gabarit - le préciser si besoin.

## 3. Formations & crédibilité

| Élément | Source | Statut |
|---|---|---|
| Toilettage comportemental - école **Feel Dog** | Texte fourni par Amélie (« j'ai commencé ma formation à l'école Feel Dog ») | ✅ mentionné |
| **Certificat de compétences aux premiers secours canin & félin** - Humanimal, 14 h | Photo du certificat (daté du 28/06/2026) | ✅ mentionné, daté « juin 2026 » sur `/comportement` |
| Année de début d'activité (2022) | BCE | ⚠️ non affiché : à ajouter si Amélie veut jouer la carte de l'expérience |

**Ne pas inventer** : aucun diplôme d'État, aucun agrément, aucune assurance n'est mentionné faute de justificatif.

## 4. Contenu commercial restant

| Élément | État | Action |
|---|---|---|
| Durée des séances | ❌ non fournie | Formulé « dépend du gabarit, du pelage et du tempérament », sans chiffre |
| Produits utilisés | ❌ non précisés | Aucune marque citée |
| Zone desservie | ⚠️ déduite | « Écaussinnes-d'Enghien, Seneffe, Nivelles, Soignies » + déplacement 15 km : à confirmer |
| Avis clients | ❌ aucun | Aucun témoignage inventé. À ajouter seulement avec de vrais avis (ou un lien vers la fiche Google) |
| Disponibilités | ⚠️ le brief parlait de « début juin » | Date passée : remplacée par « les disponibilités sont limitées », sans date inventée |

## 5. Points juridiques

- **Mentions légales** : complètes et cohérentes avec la BCE. La clause de compétence territoriale (« tribunaux de l'arrondissement de Charleroi ») et le Service de Médiation pour le Consommateur doivent être relus par Amélie ou son comptable.
- **Photos** : deux photos réelles (portrait, stand) + illustrations Pexels annoncées comme telles. Accord écrit des propriétaires d'animaux à récupérer pour les prochaines photos.
- **Logo** : propriété d'Amélie, reproduit sans modification. Les fichiers vectoriels d'origine (AI/EPS/SVG) seraient un plus pour l'impression.
- **Accessibilité** : contrastes vérifiés (voir `CHARTE.md`), navigation clavier, `aria-expanded` sur le menu, `sr-only` sur les liens externes. Pas d'audit automatisé complet.

## 6. Décisions prises sans Amélie

1. **Ton** : direct, sans superlatifs, qui assume les limites (« il y a des jours où on ne fait pas tout »).
2. **Pas d'emoji dans les titres** : les 🌟🐾 des messages Facebook sont traduits en signe de marque (patte, or).
3. **Pas de formulaire de contact** : sans backend, un formulaire qui n'envoie rien est pire qu'un `mailto:`.
4. **Un seul animal à la fois** : le brief dit « places très limitées ». Le site en fait un argument.
5. **« Toilettage bien-être » + « comportemental »** : ses supports utilisent les deux termes. Le site garde « comportemental » comme mot-clé principal et « bien-être » comme promesse.
