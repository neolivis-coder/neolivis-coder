<p align="center"><a href="README.md">English</a> · <b>Français</b> · <a href="README.fa.md">فارسی</a></p>

# Historique des projets — chaque version, du premier commit à aujourd’hui

Les chiffres viennent de l’historique Git de chaque dépôt (état au 26 décembre 2026). Les dates sont celles de l’intégration dans la branche principale. Le code des dépôts *privés* reste fermé ; cette page décrit seulement ce qui a changé.

| Projet | Dépôt | Premier commit | Commits | Pull requests fusionnées | Version actuelle |
|---|---|---|---|---|---|
| [NeoLivis Gym](#neolivis-gym) | privé | 16 nov. 2026 | 359 | 22 | 0.15 + CRM |
| [Kaavoosh](#kaavoosh) | privé | 19 nov. 2026 | — | 4 | 0.6.0 en ligne |
| [Femme · Vie · Liberté](#femme--vie--liberté) | [public](https://github.com/neolivis-coder/freedomwoman-site) | 23 déc. 2026 | 58 | — | mises à jour quotidiennes |
| [Plateforme NeoLivis](#plateforme-neolivis) | privé | 2 nov. 2026 | 169 | — | core 0.11 |
| [Produits NeoLivis](#produits-neolivis) | privé | 9 nov. 2026 | 14 | 1 | 16 thèmes et extensions |
| [Goldphone / Neo Mobile](#goldphone--neo-mobile) | privé | 23 nov. 2026 | 33 | — | 1.0 |
| [Neo Estate](#neo-estate) | privé | 27 nov. 2026 | 27 | — | installateur 0.5 |
| [LikeServic Market](../portfolio/likeservic-market.fr.md) | privé | 1 janv. 2027 | 11 | — | 1.5.0 |
| [Ce profil](#ce-profil) | public | 8 nov. 2026 | 77 | — | — |

## NeoLivis Gym

Logiciel de gestion de salles (Laravel 12, Filament 4, PostgreSQL avec sécurité au niveau des lignes).

| Date | Version / fusion | Ce qui a changé |
|---|---|---|
| 30 nov. 2026 | **v0.3** (PR #1) | Première application fonctionnelle : clubs, membres, abonnements, accueil, cours, factures ; espace de travail simple ; installation locale et de test |
| 6 déc. 2026 | **v0.4 – v0.8** (PR #2) | Modules (boutique, bien-être, personnel, marketing, documents), renforcement de la sécurité, tableaux de bord par rôle, deux apparences (tuiles et ruban), fiche membre 360° |
| 7 déc. 2026 | PR #3 | Mention du développeur |
| 20 déc. 2026 | **v0.9 – v0.11** (PR #4) | Préparation du pilote, contrats et documents, relances, relevés bancaires (camt.054) en brouillon, paquets par pays, troisième apparence |
| 20 déc. 2026 | **v0.11.1** (PR #5, #7, #8) | Double authentification hors d’un club, bouton de changement de mot de passe |
| 23 déc. 2026 | **v0.12** (PR #9) | Recette du propriétaire (tours 1 à 3) : périodes comptables, site produit avec demandes d’abonnement, corrections de sécurité |
| 23 déc. 2026 | **v0.13.0** (PR #10 – #14) | Corrections d’un nouveau test indépendant ; exception de dépendance documentée avec date de fin ; CI allégée |
| 24 déc. 2026 | **QA6, QA7** (PR #15, #16) | Corrections de l’audit en direct et du test complet : appareils, droit d’accès des abonnements, facturation annuelle, galerie, carte de membre, présence |
| 24 déc. 2026 | **v0.14.0** (PR #17) | Version publiée |
| 24 déc. 2026 | **v0.15.0** (PR #18) | Expérience membre : invitations, renouvellement en ligne, demandes d’aide, notifications, bandeau de décision à l’accueil ; tests de performance et de restauration des sauvegardes |
| 24 déc. 2026 | **CRM phase 1** (PR #19) | CRM du club : tableau des prospects, fiche prospect, tâches de suivi, widget du tableau de bord, entonnoir, onglet de suivi des membres, nouvelles automatisations |
| 26 déc. 2026 | Corrections pilote (PR #20) | Suite au rapport de test pilote : carte d’accueil après la dernière entrée d’essai, essai retiré de la liste de vente, export des membres réservé aux responsables, pages d’erreur avec retour |
| 26 déc. 2026 | Revue CRM phase 1 (PR #21) | Corrections de la revue de sécurité : doublons limités au site, effacement des notes de tâches, tâches qui suivent le site du membre |
| 26 déc. 2026 | **CRM phase 2** (PR #22) | CRM commercial NeoLivis dans le panneau plateforme : étapes, responsables, valeur, tâches, rapport des ventes ; séparation stricte des données des clubs ; nettoyage des demandes de plus de 24 mois désormais effectif |

**Volontairement inchangé :** pas encore d’envoi réel d’e-mails, de SMS ou de WhatsApp (simulé et signalé tant qu’aucun prestataire n’est choisi) ; le paiement en ligne reste simulé tant qu’aucun contrat avec un prestataire n’existe.

## Kaavoosh

Moteur de recherche persan (Python 3.12, FastAPI, Tantivy, PostgreSQL 16).

| Date | Version / fusion | Ce qui a changé |
|---|---|---|
| 20 nov. 2026 | **0.1.0** (MVP) | Base de 23 tables, traitement du persan, robot d’exploration (robots.txt, sitemaps, doublons), index Tantivy BM25 et classement explicable, opérateurs de recherche avancés, fiches d’entreprises avec horaires, connexion par SMS, double authentification pour les admins, outils webmaster, panneau d’administration, Docker et sauvegardes chiffrées |
| 25 déc. 2026 | **0.2.1** + robot renforcé (PR #1) | Client HTTP sécurisé central (protection SSRF et DNS rebinding), sitemaps en flux protégés contre les « XML bombs », limites par domaine, panneau de contrôle du robot, garde-fous de configuration en production |
| 26 déc. 2026 | **0.3.0** (PR #1) | Le robot démarre et s’alimente seul ; amélioration du design |
| 26 déc. 2026 | **0.4.0** (PR #2, #3) | Design simplifié, inscription publique des entreprises, interface en 13 langues, connexion adaptée au mobile, archives et médias |
| 24 déc. 2026 | **0.7.0** (ligne séparée, pas encore fusionnée) | Refonte complète, formulaire d’annonce par étapes, tableau de bord du propriétaire — en cours de réconciliation avec la ligne 0.4 |
| 26 déc. 2026 | **0.5.0–0.6.0** (PR #3, #4) | Responsive, inscription e-mail/téléphone, contrôles code national/postal, cartes entreprises avec appel/itinéraire/ouvert-fermé, archive des catégories, recherche images/vidéos réelle, panneau admin avec validation, tickets et CRM, connexion admin sécurisée, crédit créateur ; puis embellissement, recherche vraiment responsive et contraste AA — fusionné et déployé. Inchangé : fournisseurs e-mail/SMS encore à choisir, envoi honnêtement en file/désactivé |

**Choix gardés depuis la 0.1 :** Tantivy plutôt qu’un serveur de recherche séparé, pages rendues côté serveur plutôt qu’un framework JavaScript, module persan maison plutôt qu’une bibliothèque lourde — moins de pièces et moins de mémoire sur un serveur en Iran.

## Femme · Vie · Liberté

Site d’actualité multilingue, mémorial et archive des droits humains (site statique ; persan, arabe, anglais, français, allemand).

| Date | Ce qui a changé |
|---|---|
| 23 déc. 2026 | Création du dépôt, publication automatique sur Neocities avec contrôle |
| 24 déc. 2026 | Nouveau design (thème et interactions) et premières mises à jour quotidiennes |
| 25 déc. 2026 | README multilingue, guide de contribution et bannière |
| 26 déc. 2026 | Mise à jour quotidienne, métadonnées des pages nettoyées |

## Plateforme NeoLivis

Site du studio sur WordPress, WooCommerce et Elementor, six langues.

| Date | Version | Ce qui a changé |
|---|---|---|
| 2 nov. 2026 | thème enfant 0.2 | Début du projet, polices hébergées sur place, langues installées en une commande |
| 3 nov. 2026 | — | Traductions des catégories, aperçu de démo en direct sur ordinateur et téléphone |
| 7 nov. 2026 | core 0.7 → 0.10.6, Chat 0.1 – 0.2 | Circuit des demandes, chat maison avec fichiers et messages vocaux, projets, annuaire d’experts, offres d’emploi, soumissions des vendeurs, rôles, double authentification du personnel, sauvegardes quotidiennes |
| 8 nov. 2026 | **0.11.0** | Forfaits de site payables en plusieurs fois, cache de pages (≈0,04 s) |
| 15 – 29 nov. 2026 | — | Démos du portfolio, une page par thème et extension (16 pages × 6 langues), filtres |
| 18 – 24 déc. 2026 | — | Page de cas NeoLivis Gym (21 écrans), photos des catégories, textes Kaavoosh 0.7 et NeoLivis Gym 0.15 en six langues |

## Produits NeoLivis

Thèmes et extensions (restaurant, réseau de salles, pharmacie, médical, clinique esthétique, chirurgie, boutique de cadeaux, téléphonie, salon, logiciel de salles).

| Date | Ce qui a changé |
|---|---|
| 9 nov. 2026 | Code des produits importé depuis les serveurs (restaurant, pharmacie, médical, clinique esthétique, chirurgie …) |
| 15 nov. 2026 | Documentation en anglais, français et persan, une capture par fonctionnalité |
| 19 nov. 2026 | LikeServic Gift 1.1.5 (cache, accessibilité), puis refonte « Swiss Premium » (2.0) |
| 25 nov. 2026 | Neo Mobile (téléphonie) |
| 28 – 29 nov. 2026 | Boutique de cadeaux 2.1.0 (packs, comptes revendeurs, catalogue imprimable) ; une section par thème et extension |
| 6 déc. 2026 | Pages produit NeoLivis Gym (PR #1) |

**Lignes ouvertes pas encore fusionnées :** salon/barbier (mode vitrine), préproduction téléphonie, épicerie — à revoir et fusionner.

## Goldphone / Neo Mobile

Boutique de téléphonie en cinq langues pour Goldphone Sàrl (Lausanne, Montreux).

| Date | Ce qui a changé |
|---|---|
| 23 nov. 2026 | Extension principale, thème et « Studio », 367 modèles, prix des réparations, installation en une commande ; verrou de stock pour les pièces uniques, vitesse et accessibilité |
| 24 nov. 2026 | Installateur de démo, photos de reprise, stock par boutique, deuxième apparence « nova » |
| 25 nov. 2026 | Troisième apparence « aurora », section téléphone animée au défilement |
| 28 – 29 nov. 2026 | Bandeau de confiance, tableau des réparations par modèle avec délai et garantie, certificat de réparation, six nouveaux guides en cinq langues |

## Neo Estate

Plateforme immobilière sur WordPress (Lausanne CHF, Montréal CAD ; 4 langues).

| Date | Version | Ce qui a changé |
|---|---|---|
| 27 nov. 2026 | **0.1.0** | Cœur de la plateforme : annonce → modération → recherche → messages ; séjours ; mise en ligne sur real.likenic.com |
| 28 nov. 2026 | installateur 0.3 – 0.4, 0.2.0 | Un paquet par module, déploiement automatique pour cPanel, module travaux, chiffres de confiance, vérification en 4 points, données structurées |
| 29 nov. 2026 | installateur 0.5 | Dossier locataire, pages de quartier en quatre langues |

## LikeServic Market

| Date | Version | Nouveautés | Problèmes corrigés |
|---|---|---|---|
| 1 janv. 2027 | **1.5.0** | Deux styles culturels, Iran et Afghanistan, à changer d’un clic. NeoLivis Bazar : une rue d’étals, de jour ou aux lanternes, des emballages à tourner, un coffret à composer. | Le style 1.4.0 disait trop peu de la culture de la boutique. Certains fonds n’apparaissaient qu’au défilement. |
| 1 janv. 2027 | **1.4.0** | Odoo suit toute la vente : commande confirmée et stock réservé, stock diminué à la remise, facture créée ; le stock libre revient sur le site toutes les cinq minutes. Nouveau style inspiré des niches persanes, 141 produits détourés. Deuxième boutique fournie : NeoLivis Bazar, avec son logo et ses emballages. | Deux adresses e-mail presque identiques pouvaient désigner le même client. Les produits non suivis par Odoo passaient en rupture. Le stock affiché ignorait les pièces réservées. Un écart de TVA pouvait entrer en comptabilité ; la commande reste désormais en devis. |
| 1 janv. 2027 | **1.3.0** | Chaque produit a sa forme (séché, frit, cuisiné…), son emballage et sa description en cinq langues ; filtre par forme ; bloc « À ne pas confondre ». | Des produits proches partageaient un panier et prêtaient à confusion ; noms en double. |
| 1 janv. 2027 | **1.2.0** | Vraies photos de produits partout, cadrées une à une. | Les plats dessinés ne montraient pas le produit vendu ; photos portant la marque d’un autre commerce. |
| 1 janv. 2027 | **1.1.0** | Tables de fête, « commander à nouveau », images de partage, générateur de publications et de flyer. | Pages lourdes ; cookies de suivi posés par défaut par le logiciel de boutique. |
| 1 janv. 2027 | **1.0.0** | Première version : thème et extensions propres, cinq langues, 219 produits, commandes régulières et spéciales, comptes pros, chat, application installable, licence par domaine. | — |

_Chaque mise à jour est ajoutée à ce tableau._

## Ce profil

| Date | Ce qui a changé |
|---|---|
| 8 – 15 nov. 2026 | Présentation, aperçu des produits, galerie, visites guidées EN/FR/FA |
| 18 – 29 nov. 2026 | Visites Salon, Neo Mobile, Neo Estate ; tableau des thèmes et extensions |
| 1 – 17 déc. 2026 | Visite et vidéos NeoLivis Gym (matériel pour les réseaux sociaux dans `social/`) |
| 26 déc. 2026 | Nouvelle présentation en anglais, français et persan ; ajout de Kaavoosh et de Femme·Vie·Liberté ; cette page d’historique |
