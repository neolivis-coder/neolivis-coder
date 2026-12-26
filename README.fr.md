<p align="center"><a href="README.md">English</a> · <b>Français</b> · <a href="README.fa.md">فارسی</a></p>

# Morteza Delavar — ingénieur logiciel et développeur web

Ingénieur informatique et développeur web dans le canton de Vaud, en Suisse. Je conçois et développe de bout en bout des **logiciels métier, un moteur de recherche et des plateformes web** : idée produit, modèle de données, sécurité, interface multilingue, tests, mise en ligne et suivi.

**NeoLivis** · produits et projets web — [neo.likenic.com](https://neo.likenic.com/) · **LikeServic** · services informatiques et numériques en Europe — [likeservic.com](https://likeservic.com/) · **LikeNic** · hébergement, domaines et serveurs — [likenic.com](https://likenic.com/)

> Le code des produits commerciaux reste privé ; chaque installation est configurée pour le client. Les parties publiques (ce profil, les visites guidées, le site Femme·Vie·Liberté) sont ouvertes.

## En bref

| | |
|---|---|
| **Produits** | 8 projets actifs : logiciel de gestion de salles (SaaS), moteur de recherche persan, plateforme immobilière, sites de commerce et de santé, archive des droits humains |
| **Langues livrées** | Français, allemand, anglais, italien, persan (de droite à gauche), arabe, turc — chacune écrite pour ses lecteurs |
| **Technologies** | PHP 8 / Laravel 12 / Filament 4 · Python 3.12 / FastAPI · PostgreSQL 16 (sécurité au niveau des lignes) · WordPress / WooCommerce / Elementor · Playwright · Docker |
| **Méthode** | Chaque modification a un test automatique ou un contrôle dans le navigateur ; revue de sécurité avant chaque version ; nLPD suisse et RGPD européen pris en compte |
| **Historique** | Les versions et fusions de chaque projet, du premier commit à aujourd’hui : [history/](history/README.fr.md) |

## Projets phares

### NeoLivis Gym — logiciel de gestion de salles (SaaS)
<a href="portfolio/gym-saas.fr.md"><img src="images/neogym-desktop.webp" width="420" alt="NeoLivis Gym"></a>

Logiciel pour salles de sport et studios : accueil avec entrée par QR, fiche membre 360°, abonnements et suspensions, planning des cours, factures avec QR-facture suisse, périodes comptables, rapports, personnel et planning, casiers intelligents, application membre (PWA), **et depuis décembre 2026 deux CRM** : un CRM pour le club (tableau des prospects, tâches de suivi, entonnoir) et le CRM commercial de NeoLivis.
- Laravel 12, Filament 4, PostgreSQL avec **sécurité au niveau des lignes** : les données de chaque club sont séparées dans la base elle-même.
- 9 rôles et environ 90 droits vérifiés côté serveur, limitation par site, double authentification pour les rôles sensibles.
- 5 langues (FR, DE, IT, EN, FA). **784 tests automatiques**, contrôles dans le navigateur avec audits d’accessibilité.
- Statut : **v0.15 + CRM**, pilote avec un club suisse en préparation. [Visite guidée](portfolio/gym-saas.fr.md) · [historique](history/README.fr.md#neolivis-gym)

### Kaavoosh — moteur de recherche persan
<img src="images/kaavoosh-banner.svg" width="420" alt="Kaavoosh — moteur de recherche persan">

Un moteur de recherche pour les entreprises, services et contenus iraniens, conçu pour tourner sur un serveur en Iran et continuer à fonctionner si l’internet international est coupé : **robot d’exploration, index Tantivy (BM25) et classement propres**, module de langue persane dédié, fiches d’entreprises gérées par leurs propriétaires, outils pour webmasters, connexion par SMS et panneau d’administration.
- Python 3.12, FastAPI + Jinja2 (rendu serveur, RTL, PWA), PostgreSQL 16, Docker.
- Robot d’exploration renforcé (protection SSRF et « XML bomb », limites par domaine). Interface en 13 langues.
- Statut : **v0.5.0** en ligne sur kaavoosh.ir (fusionnée et déployée le 26 déc. 2026) : responsive, inscription e-mail/téléphone, archive des catégories, recherche images/vidéos, panneau admin avec validation des entreprises, tickets et CRM ; robot actif, index en croissance depuis zéro, aucune entreprise ni statistique fictive. Embellissement v0.6.0 fusionné ; le déploiement en ligne est une étape séparée. [Historique](history/README.fr.md#kaavoosh)

### Femme · Vie · Liberté — actualité, mémorial et archive des droits humains
<a href="https://freedomwoman.neocities.org/fr/index.html"><img src="images/freedomwoman-banner.svg" width="420" alt="Femme, Vie, Liberté"></a>

Un site non commercial et multilingue (persan, arabe, anglais, français, allemand) qui garde la mémoire des personnes tuées depuis septembre 2022 et documente les cas de droits humains en Iran — vérifié, dans le respect des familles. Conçu, écrit et compilé avec **Robabeh Kamali Ardakani**. Dépôt public : [freedomwoman-site](https://github.com/neolivis-coder/freedomwoman-site) · [Voir le site](https://freedomwoman.neocities.org/fr/index.html)

### Neo Estate — plateforme immobilière
<a href="https://real.likenic.com/"><img src="images/estate-desktop.webp" width="420" alt="Neo Estate"></a>

Location, vente, séjours courts et travaux sur devis ; annonces vérifiées, agences multi-succursales, une inscription par type de compte, 4 langues, deux marchés pilotes (Lausanne CHF, Montréal CAD). [Visite guidée](portfolio/real-estate.fr.md) · [Démo](https://real.likenic.com/)

## Sites et produits WordPress

Chaque produit se compose d’un thème (l’apparence) et d’une extension (les fonctions), modifiable dans Elementor, multilingue et installable comme une application.

| Produit | Ce qu’il fait | Statut |
|---|---|---|
| [LikeServic Restaurant](portfolio/restaurant.fr.md) | Commande à table par QR, à l’emporter, réservations, bons de cuisine, écran d’attente | En ligne chez [Restaurant Karun](https://restaurant-karun.ch/) |
| [LikeServic Gym Network](portfolio/gym-network.fr.md) | Un site de marque + un site par salle : abonnements, cours, membres | En ligne chez [GoldGym](https://goldgym.ch/) |
| [Goldphone / Neo Mobile](portfolio/mobile-store.fr.md) | Téléphonie : accessoires par modèle, occasions contrôlées, réparations, reprise ; 5 langues | Démo ([mob.likenic.com](https://mob.likenic.com/)), premier client Goldphone, Lausanne |
| [LikeServic Gift](portfolio/gift-shop.fr.md) | Souvenirs suisses : idées cadeaux, coffrets sur mesure, comptes revendeurs, catalogue imprimable ; 5 langues dont l’arabe | Démo v2.1 |
| [LikeServic Pharmacy](portfolio/pharmacy.fr.md) | Recherche de médicaments avec stock confirmé, envoi d’ordonnance, livraison | Démo |
| [LikeServic Medic](portfolio/medical-practice.fr.md) | Rendez-vous en ligne, annuaire des médecins, espace patient, rappels | Démo |
| [LikeServic Medica](portfolio/aesthetic-clinic.fr.md) | Cliniques esthétiques : soins, programmes, demandes de rendez-vous | Démo |
| [Sense Med](portfolio/surgery-practice.fr.md) | Cabinets de chirurgie : spécialités, parcours patient, rendez-vous | Démo |
| [LikeServic Salon](portfolio/barbershop.fr.md) | Coiffeurs et barbiers : réservation, file d’attente en direct, liste d’attente | En développement |
| [NEO Market](https://shop.likenic.com/) | Épicerie persane en ligne, commandes B2B pour restaurants, fret Iran → Suisse | En cours |
| [NeoLivis](https://neo.likenic.com/) | Notre site : 6 langues, démo en direct, catalogue, annuaire d’experts, offres d’emploi, chat intégré | En ligne (site de développement) |

## Galerie

<a href="https://real.likenic.com/"><img src="images/estate-desktop.webp" width="250" alt="Neo Estate (démo)"></a>
<a href="https://restaurant-karun.ch/"><img src="images/karun-desktop.webp" width="250" alt="Restaurant Karun"></a>
<a href="https://goldgym.ch/"><img src="images/goldgym-desktop.webp" width="250" alt="GoldGym"></a>
<a href="https://mob.likenic.com/"><img src="images/mob-desktop.webp" width="250" alt="Neo Mobile (démo)"></a>
<a href="https://gif.likenic.com/"><img src="images/gift-desktop.webp" width="250" alt="LikeServic Gift (démo)"></a>
<a href="https://pharm.likenic.com/"><img src="images/pharm-desktop.webp" width="250" alt="Pharmacie (démo)"></a>
<a href="https://clinic.likenic.com/"><img src="images/clinic-desktop.webp" width="250" alt="Cabinet médical (démo)"></a>
<a href="https://beuti.likenic.com/"><img src="images/beauty-desktop.webp" width="250" alt="Clinique esthétique (démo)"></a>
<a href="https://med.likenic.com/"><img src="images/med-desktop.webp" width="250" alt="Chirurgie (démo)"></a>
<a href="https://shop.likenic.com/"><img src="images/store-desktop.webp" width="250" alt="NEO Market (démo)"></a>
<a href="https://neo.likenic.com/"><img src="images/neolivis-desktop.webp" width="250" alt="NeoLivis"></a>
<a href="https://likeservic.com/"><img src="images/likeservic-desktop.webp" width="250" alt="LikeServic"></a>

Restaurant Karun et GoldGym sont des sites clients en ligne. Les autres sites sont des démos aux noms, adresses et personnes fictifs.

## Ma façon de travailler

- **Sécurité dès la conception :** droits vérifiés côté serveur, séparation des clients dans la base de données, double authentification pour les administrateurs, revue de sécurité avant chaque version, aucun secret dans le code.
- **Testé :** un test automatique pour chaque correction, contrôles dans le navigateur sur ordinateur et téléphone, audits d’accessibilité (WCAG A/AA).
- **Vraiment multilingue :** droite-à-gauche (persan, arabe) partout ; chaque langue écrite pour ses lecteurs.
- **Protection des données :** nLPD suisse et RGPD — minimisation, durées de conservation, consentement enregistré par canal.
- **Hébergement :** serveurs européens via LikeNic. Travail à distance possible. Contact : **neolivis@gmail.com** · [likeservic.com](https://likeservic.com/)
