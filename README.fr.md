<p align="center"><a href="README.md">English</a> · <b>Français</b> · <a href="README.fa.md">فارسی</a></p>

# Morteza Delavar — ingénieur logiciel et développeur web

Ingénieur informatique et développeur web dans le canton de Vaud, en Suisse. Je conçois et développe de bout en bout des **logiciels métier, un moteur de recherche et des plateformes web** : idée produit, modèle de données, sécurité, interface multilingue, tests, mise en ligne et suivi.

**NeoLivis** · produits et projets web — [neolivis.com](https://neolivis.com/) · **LikeServic** · services informatiques et numériques en Europe — [likeservic.com](https://likeservic.com/) · **LikeNic** · hébergement, domaines et serveurs — [likenic.com](https://likenic.com/)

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

**Admin Club (capture réelle, données démo) :**

<img src="portfolio/images/neogym-f-frontdesk.webp" width="420" alt="NeoLivis Gym — accueil Admin Club"> <img src="portfolio/images/neogym-f-member360.webp" width="420" alt="NeoLivis Gym — fiche membre 360">

**Member Portal (capture réelle, données démo) :**

<img src="portfolio/images/neogym-f-memberapp.webp" width="300" alt="NeoLivis Gym — application Member Portal">

Logiciel pour salles de sport et studios : accueil avec entrée par QR, fiche membre 360°, abonnements et suspensions, planning des cours, factures avec QR-facture suisse, périodes comptables, rapports, personnel et planning, casiers intelligents, application membre (PWA), **et depuis décembre 2026 deux CRM** : un CRM pour le club (tableau des prospects, tâches de suivi, entonnoir) et le CRM commercial de NeoLivis.
- Laravel 12, Filament 4, PostgreSQL avec **sécurité au niveau des lignes** : les données de chaque club sont séparées dans la base elle-même.
- 9 rôles et environ 90 droits vérifiés côté serveur, limitation par site, double authentification pour les rôles sensibles.
- 5 langues (FR, DE, IT, EN, FA). **784 tests automatiques**, contrôles dans le navigateur avec audits d’accessibilité.
- Statut : **v0.15 + CRM**, pilote avec un club suisse en préparation. [Visite guidée](portfolio/gym-saas.fr.md) · [historique](history/README.fr.md#neolivis-gym)

### Kaavoosh — moteur de recherche persan
<img src="images/kaavoosh-home.svg" width="640" alt="Kaavoosh — Iranian theme home (real screenshot)">
<img src="images/kaavoosh-home-mobile.svg" width="300" alt="Kaavoosh — Iranian theme mobile (real screenshot)">

Un moteur de recherche pour les entreprises, services et contenus iraniens, conçu pour tourner sur un serveur en Iran et continuer à fonctionner si l’internet international est coupé : **robot d’exploration, index Tantivy (BM25) et classement propres**, module de langue persane dédié, fiches d’entreprises gérées par leurs propriétaires, outils pour webmasters, connexion par SMS et panneau d’administration.
- Python 3.12, FastAPI + Jinja2 (rendu serveur, RTL, PWA), PostgreSQL 16, Docker.
- Robot d’exploration renforcé (protection SSRF et « XML bomb », limites par domaine). Interface en 13 langues.
- Statut : **v0.9.6 EN LIGNE sur kaavoosh.ir** (déployée le 27 déc. 2026) : thème iranien lapis/turquoise/or, interface responsive et simple pour tout niveau de lecture en 13 langues, inscription d’entreprise sans compte en attente de modération, recherche images/vidéos/actualités, panneau admin avec validation des entreprises, tickets et CRM. Le classement par intention exclut fermement les mauvaises catégories (par ex. électriciens pour la réparation d’ordinateur), les compteurs et la pagination sont cohérents, et le robot prend d’abord les pages de catégories services/restaurants avec file visible. Contrôle en ligne du 27 déc. 2026 : 3 473 pages indexées, 9 845 images, 146 vidéos, 38 actualités, 0 entreprise ; aucune entreprise ni statistique fictive, et certaines recherches services/restaurants restent honnêtement vides pendant la croissance de l’index. Fournisseurs e-mail/SMS/messageries pas encore connectés, affiché honnêtement. [Historique](history/README.fr.md#kaavoosh)

![Kaavoosh mobile v0.8.0](images/kaavoosh-home-390-v080.svg)

*Accueil mobile Kaavoosh (capture v0.8.0 ; v0.9.6 en ligne).*

![Kaavoosh tablette v0.8.0](images/kaavoosh-home-768-v080.svg)

*Accueil tablette Kaavoosh, v0.8.0 en ligne.*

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
| [LikeServic Market](portfolio/likeservic-market.fr.md) | Épicerie et commerce spécialisé : 5 langues, stock et factures Odoo, commandes régulières ; deux boutiques finies, Ariana et Neo Bazar | Démo v1.4.0 |
| [LikeServic Gift](portfolio/gift-shop.fr.md) | Souvenirs suisses : idées cadeaux, coffrets sur mesure, comptes revendeurs, catalogue imprimable ; 5 langues dont l’arabe | Démo v2.1 |
| [LikeServic Pharmacy](portfolio/pharmacy.fr.md) | Recherche de médicaments avec stock confirmé, envoi d’ordonnance, livraison | Démo |
| [LikeServic Medic](portfolio/medical-practice.fr.md) | Rendez-vous en ligne, annuaire des médecins, espace patient, rappels | Démo |
| [LikeServic Medica](portfolio/aesthetic-clinic.fr.md) | Cliniques esthétiques : soins, programmes, demandes de rendez-vous | Démo |
| [Sense Med](portfolio/surgery-practice.fr.md) | Cabinets de chirurgie : spécialités, parcours patient, rendez-vous | Démo |
| [LikeServic Salon](portfolio/barbershop.fr.md) | Coiffeurs et barbiers : réservation, file d’attente en direct, liste d’attente | En développement |
| [NEO Market](https://shop.likenic.com/) | Épicerie persane en ligne, commandes B2B pour restaurants, fret Iran → Suisse | En cours |
| [NeoLivis](https://neolivis.com/) | Notre site : 6 langues, démo en direct, catalogue, annuaire d’experts, offres d’emploi, chat intégré | En ligne (site de développement) |


## Catalogue WordPress complet — chaque thème et extension

Chaque produit ci-dessous est un thème ou une extension réelle que j'ai écrite. Les captures sont de vrais écrans du site en ligne ou de la démo (données fictives, aucune donnée personnelle). Le code reste privé ; l'installation est faite par client.

### LikeServic Restaurant

<img src="portfolio/images/karun-desktop.webp" width="420" alt="LikeServic Restaurant — real screenshot">

Restaurants : commande QR à table, à emporter, réservations, tickets cuisine. **Statut:** En ligne — Restaurant Karun

| Thème / extension | Version |
|---|---|
| Theme likeservic + child | 3.0.3 |
| Plugin likeservic-restaurant | 1.3.3 |

### LikeServic Gym Network

<img src="portfolio/images/goldgym-desktop.webp" width="420" alt="LikeServic Gym Network — real screenshot">

Chaînes de fitness : site de marque et un site par salle, abonnements et cours. **Statut:** En ligne — GoldGym

| Thème / extension | Version |
|---|---|
| Tailored network installation (WooCommerce) | — |

### Goldphone / Neo Mobile

<img src="portfolio/images/mob-desktop.webp" width="420" alt="Goldphone / Neo Mobile — real screenshot">

Magasins de téléphonie : accessoires par modèle, occasions vérifiées, réparations, reprise ; 5 langues. **Statut:** Démo ; premier client Goldphone

| Thème / extension | Version |
|---|---|
| Theme goldphone + goldphone-child | 1.0.0 |
| Plugin gp-core / Neo Mobile Core | 1.0.0 |
| Mobile Retail theme + core (staging line) | — |

### LikeServic Market

<img src="portfolio/images/market-desktop.webp" width="420" alt="LikeServic Market — Neo Bazar"> <img src="portfolio/images/market-ariana-home.webp" width="420" alt="LikeServic Market — Ariana">

Épiceries et commerces spécialisés : un produit, deux boutiques finies, stock et factures Odoo ; 5 langues. **État :** Démo v1.4.0

| Thème / extension | Version |
|---|---|
| Theme likeservic-market + ariana / neobazar | 1.4.0 |
| Plugin likeservic-market | 1.4.0 |
| Plugin likeservic-orders | 1.0.0 |

### LikeServic Gift

<img src="portfolio/images/gift-desktop.webp" width="420" alt="LikeServic Gift — real screenshot">

Boutiques de souvenirs suisses : catalogue, idée cadeau, coffrets, espace pro ; 5 langues. **Statut:** Démo v2.1

| Thème / extension | Version |
|---|---|
| Theme likeservic-gift-child | 2.0.3 |
| Plugin likeservic-gift | 2.1.0 |

### LikeServic Pharmacy

<img src="portfolio/images/pharm-desktop.webp" width="420" alt="LikeServic Pharmacy — real screenshot">

Pharmacies : stock confirmé, envoi d'ordonnance, livraison, comptes pro. **Statut:** Démo

| Thème / extension | Version |
|---|---|
| Theme likeservic-pharmacy-child | 1.0.0 |
| Plugin likeservic-pharmacy | 1.5.0 |

### LikeServic Medic

<img src="portfolio/images/clinic-desktop.webp" width="420" alt="LikeServic Medic — real screenshot">

Cabinets médicaux : rendez-vous en ligne, annuaire, espace patient, rappels. **Statut:** Démo

| Thème / extension | Version |
|---|---|
| Theme likeservic-medica + child | 1.4.0 |
| Plugin likeservic-medic | 1.4.0 |

### LikeServic Medica

<img src="portfolio/images/beauty-desktop.webp" width="420" alt="LikeServic Medica — real screenshot">

Cliniques esthétiques : recherche de soin, programmes, demandes de rendez-vous. **Statut:** Démo

| Thème / extension | Version |
|---|---|
| Theme ls-clinique | 1.7.1 |
| Plugin likeservic-medica | 1.7.1 |

### Sense Med

<img src="portfolio/images/med-desktop.webp" width="420" alt="Sense Med — real screenshot">

Cabinets de chirurgie : spécialités, parcours patient, rendez-vous. **Statut:** Démo

| Thème / extension | Version |
|---|---|
| Theme sense-med + child | 1.0.0 |
| Plugin sense-core | 1.0.4 |

### LikeServic Salon

<img src="portfolio/images/salon-desktop.webp" width="420" alt="LikeServic Salon — real screenshot">

Salons de coiffure/barbier : réservation, file en direct, liste d'attente, agenda. **Statut:** En finition (0.11.1)

| Thème / extension | Version |
|---|---|
| Theme ls-salon + child | 0.11.1 |
| Plugin likeservic-salon | 0.11.1 |

### NEO Market / NEO Store

<img src="images/store-desktop.webp" width="420" alt="NEO Market / NEO Store — real screenshot">

Épicerie persane, commandes B2B, fret Iran→Suisse. **Statut:** En cours

| Thème / extension | Version |
|---|---|
| Theme neo-store + child | — |
| Plugins neo-core, neo-cargo, neo-chat, neo-elementor, neo-odoo | — |

### Neo Estate

<img src="portfolio/images/estate-desktop.webp" width="420" alt="Neo Estate — real screenshot">

Immobilier : annonces vérifiées, location, vente, séjours, travaux sur devis. **Statut:** Démo / pilote Lausanne et Montréal

| Thème / extension | Version |
|---|---|
| Theme estate-theme | 0.2.6 |
| Installer / modules | 0.5.0 |
| Plugin estate-platform-core | 0.5.0 |
| Plugin estate-accounts | 0.5.0 |
| Plugin estate-areas | 0.5.0 |
| Plugin estate-assistant | 0.5.0 |
| Plugin estate-billing | 0.5.0 |
| Plugin estate-chat | 0.5.0 |
| Plugin estate-dossier | 0.5.0 |
| Plugin estate-elementor | 0.5.0 |
| Plugin estate-engage | 0.5.0 |
| Plugin estate-integrations | 0.5.0 |
| Plugin estate-jurisdictions | 0.5.0 |
| Plugin estate-leads | 0.5.0 |
| Plugin estate-listings | 0.5.0 |
| Plugin estate-markets | 0.5.0 |
| Plugin estate-notifications | 0.5.0 |
| Plugin estate-onboarding | 0.5.0 |
| Plugin estate-pro | 0.5.0 |
| Plugin estate-requests | 0.5.0 |
| Plugin estate-roommates | 0.5.0 |
| Plugin estate-search | 0.5.0 |
| Plugin estate-stays | 0.5.0 |
| Plugin estate-staysplus | 0.5.0 |
| Plugin estate-theme-core | 0.5.0 |
| Plugin estate-trust | 0.5.0 |
| Plugin estate-visits | 0.5.0 |
| Plugin estate-works | 0.5.0 |

### NeoLivis platform

<img src="images/neolivis-desktop.webp" width="420" alt="NeoLivis platform — real screenshot">

Site du studio : catalogue, démos, experts, emplois, chat, licences ; 6 langues. **Statut:** Site de développement en ligne

| Thème / extension | Version |
|---|---|
| Theme neolivis-child | — |
| Plugin neolivis-core | — |
| Plugin neolivis-elementor | — |
| Plugin neolivis-billing | — |
| Plugin neolivis-chat | — |
| Plugin neolivis-experts | — |
| Plugin neolivis-jobs | — |
| Plugin neolivis-licensing | — |
| Plugin neolivis-projects | — |
| Plugin neolivis-sellers | — |

### LikeServic website

<img src="images/likeservic-desktop.webp" width="420" alt="LikeServic website — real screenshot">

Site de la marque de services IT et digitaux en Europe. **Statut:** En ligne

| Thème / extension | Version |
|---|---|
| Theme likeservic-theme | 1.4.2 |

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
<a href="https://neolivis.com/"><img src="images/neolivis-desktop.webp" width="250" alt="NeoLivis"></a>
<a href="https://likeservic.com/"><img src="images/likeservic-desktop.webp" width="250" alt="LikeServic"></a>

Restaurant Karun et GoldGym sont des sites clients en ligne. Les autres sites sont des démos aux noms, adresses et personnes fictifs.

## Ma façon de travailler

- **Sécurité dès la conception :** droits vérifiés côté serveur, séparation des clients dans la base de données, double authentification pour les administrateurs, revue de sécurité avant chaque version, aucun secret dans le code.
- **Testé :** un test automatique pour chaque correction, contrôles dans le navigateur sur ordinateur et téléphone, audits d’accessibilité (WCAG A/AA).
- **Vraiment multilingue :** droite-à-gauche (persan, arabe) partout ; chaque langue écrite pour ses lecteurs.
- **Protection des données :** nLPD suisse et RGPD — minimisation, durées de conservation, consentement enregistré par canal.
- **Hébergement :** serveurs européens via LikeNic. Travail à distance possible. Contact : **neolivis@gmail.com** · [likeservic.com](https://likeservic.com/)
