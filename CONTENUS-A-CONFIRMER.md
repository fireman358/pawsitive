# Contenus à confirmer avant mise en ligne

Ce qui a été **vérifié**, ce qui vient du brief, et ce qui reste à trancher avec Amélie. Tant que les points « à confirmer » ne sont pas réglés, le site reste en `noindex` (voir `MISE-EN-PRODUCTION.md`).

## 1. Identité & BCE — vérifié le 28/11/2026

Source : [BCE Public Search](https://kbopub.economie.fgov.be/kbopub/toonondernemingps.html?lang=fr&ondernemingsnummer=827539266) (SPF Économie).

| Donnée | Valeur BCE | Statut |
|---|---|---|
| Numéro d'entreprise | **0827.539.266** | ✅ confirmé, actif |
| Dénomination | **Patte, Amélie** | ✅ confirmé |
| Type d'entité | Personne physique | ✅ |
| Situation juridique | Normale depuis le 24/10/2022 | ✅ |
| Début d'activité | 22/09/2022 | ✅ |
| Assujettissement TVA | depuis le 01/11/2022 | ✅ |
| Unité d'établissement | 2.337.039.509 — **Amélie Patte** | ✅ |
| **Adresse d'exploitation** | **Rue des Digues 3, 7190 Écaussinnes** | ⚠️ **à confirmer** (voir ci-dessous) |
| Activité principale | 96.993 — services de soins autres que vétérinaires pour animaux de compagnie | ✅ |
| Activité | 96.99301 — **toilettage d'animaux domestiques** | ✅ |
| Activité secondaire | 47.781 — commerce de détail de combustibles | ✅ (héritage, non utilisé sur le site) |

### ⚠️ Adresse : 3 ou 6 ?

- Le brief indiquait « rue des digues 6 à Ecaussinnes ».
- La **BCE indique « Rue des Digues 3, 7190 Écaussinnes »** (unité d'établissement active depuis le 01/10/2022).
- Un annuaire professionnel (Pagesdor) affiche aussi « Rue des Digues 3 ».

Le site publie **le numéro 3**, celui de la BCE : c'est le seul qui puisse figurer sur des mentions légales sans risque. **À faire** : demander à Amélie si le salon se trouve au 3 ou au 6. Si c'est le 6, il faut aussi mettre à jour la BCE (guichet d'entreprises) — un écart entre l'adresse publiée et l'adresse officielle est un vrai problème en cas de contrôle ou de litige.

Le numéro est à changer à **6 endroits** : l'accueil (`index.html` : bandeau du héros, carte contact, JSON-LD), `contact.html` (3 fois), `mentions-legales.html`, le lien `hasMap`/Google Maps, et le pied de page (injecté sur toutes les pages).

### ⚠️ Téléphone

- Brief : **0499 38 21 68** → utilisé partout.
- Pagesdor affiche deux autres numéros (067 77 10 56 et 0498 22 13 96), probablement antérieurs.
- **À confirmer** : le 0499 est-il bien le numéro à publier ?

### Autres données

- **E-mail** : `patte.amelie@gmail.com` (brief) ✅.
- **Nom commercial** : « Pawsitive Attitude by Amé » / « La Pawsitive Attitude ». La graphie retenue sur le site est **Pawsitive Attitude by Amé** (sans emoji, sans majuscule intempestive) — les emoji 🌟🐾 sont réservés aux réseaux sociaux.
- **Horaires** : ❌ **inconnus**. Le site dit « uniquement sur rendez-vous », sans plage horaire inventée. À fournir si Amélie veut afficher des jours.
- **Réseaux sociaux** : ❌ aucune URL fournie. Rien n'est affiché — un lien mort serait pire que pas de lien.
- **Domaine** : `pawsitive-attitude.be` est un **nom de travail**. À vérifier auprès de DNS Belgium avant toute communication.

## 2. Contenu commercial

| Élément | État | Action |
|---|---|---|
| Tarifs | ❌ aucun montant fourni | La page `/tarifs` explique **comment** le prix se fixe et propose un devis. Dès qu'Amélie donne sa grille, on remplit le tableau (classe `.price` déjà prête). |
| Durée des séances | ❌ non fournie | Formulé « dépend de la taille, du pelage et du tempérament », sans chiffre |
| Prestations exactes | ⚠️ déduites du métier | La liste (bain, coupe, démêlage, sous-poil, griffes, oreilles, yeux) est standard mais **doit être validée** : Amélie fait-elle les coupes tondeuse ? Le dépoilage ? |
| Produits utilisés | ❌ non précisés | Aucune marque citée |
| Ancienneté / formation | ⚠️ partiel | Le brief parle d'une « formation aux techniques de toilettage comportemental ». Aucun diplôme, aucune date, aucun organisme n'est cité : **rien n'a été inventé**. Si Amélie veut afficher sa formation, fournir l'intitulé exact et l'année. |
| Zone desservie | ⚠️ déduite | « Écaussinnes et alentours (Seneffe, Nivelles, Soignies) » : à confirmer, notamment pour un éventuel déplacement à domicile |
| Avis clients | ❌ aucun | Aucun témoignage n'a été inventé. Cette section n'existe pas. À ajouter seulement avec de vrais avis (ou un lien vers la fiche Google). |
| Disponibilités | ⚠️ le brief mentionnait « début juin » | Date passée au moment de la livraison : remplacée par « les disponibilités sont limitées », sans date inventée. À mettre à jour avec le vrai agenda. |

## 3. Points juridiques à valider

- **Mentions légales** : le contenu est complet et cohérent avec la BCE, mais la clause de compétence territoriale (« tribunaux de l'arrondissement de Charleroi ») et la référence au Service de Médiation pour le Consommateur doivent être relues par Amélie (ou son comptable).
- **Assurance** : aucune mention d'assurance RC professionnelle n'est présente. Si Amélie en a une, l'afficher rassure (facultatif).
- **Photos** : les images actuelles sont des illustrations Pexels (mentionné dans les mentions légales). Dès que les vraies photos arrivent, retirer cette ligne.
- **Accessibilité** : contrastes vérifiés (voir `CHARTE.md`), navigation clavier, `aria-expanded` sur le menu, `sr-only` sur les liens externes. Aucun audit automatisé complet n'a été lancé.

## 4. Décisions prises sans Amélie

Ces choix sont réversibles et documentés, mais il faut qu'elle les connaisse :

1. **Ton éditorial** : direct, sans superlatifs, qui assume les limites (« il y a des jours où on ne fait pas tout »). C'est ce qui différencie le site d'une page Facebook.
2. **Pas d'emoji dans les titres** : les 🌟🐾 du brief sont conservés dans l'esprit (patte-cœur) mais pas en caractère.
3. **Pas de formulaire de contact** : sans backend, un formulaire qui n'envoie rien est pire qu'un lien `mailto:`. Le site mise sur téléphone + e-mail, avec un message pré-rempli.
4. **Pas de prix** : voir plus haut.
5. **Pas de témoignages** : voir plus haut.
6. **Un seul animal à la fois** : le brief dit « places très limitées ». Le site en fait un argument (« un animal à la fois »), pas une excuse.
