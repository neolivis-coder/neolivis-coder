<p align="center"><b>English</b> · <a href="README.fr.md">Français</a> · <a href="README.fa.md">فارسی</a></p>

# Morteza Delavar — software engineer & web developer

IT engineer and web developer in the canton of Vaud, Switzerland. I design and build **business software, a search engine and web platforms** end to end: product idea, data model, security, multilingual interface, tests, deployment and support.

**NeoLivis** · products and web projects — [neolivis.com](https://neolivis.com/) · **LikeServic** · IT and digital services in Europe — [likeservic.com](https://likeservic.com/) · **LikeNic** · hosting, domains and servers — [likenic.com](https://likenic.com/)

> Source code of commercial products stays private; each installation is set up for the client. The public parts (this profile, the guided tours, the Woman·Life·Freedom site) are open.

## At a glance

| | |
|---|---|
| **Products** | 8 active projects: club management SaaS, Persian search engine, real-estate platform, retail and health websites, a human-rights archive |
| **Languages delivered** | French, German, English, Italian, Persian (right-to-left), Arabic, Turkish — each written for its readers |
| **Stack** | PHP 8 / Laravel 12 / Filament 4 · Python 3.12 / FastAPI · PostgreSQL 16 (row-level security) · WordPress / WooCommerce / Elementor · Playwright · Docker |
| **Way of working** | Every change has an automated test or a browser check; security review before each release; Swiss nLPD and EU GDPR in mind |
| **History** | Every project's versions and merges, from the first commit to today: [history/](history/README.md) |

## Flagship projects

### NeoLivis Gym — club management software (SaaS)
<a href="portfolio/gym-saas.md"><img src="images/neogym-desktop.webp" width="420" alt="NeoLivis Gym"></a>

**Admin Club (real screenshot, demo data):**

<img src="portfolio/images/neogym-f-frontdesk.webp" width="420" alt="NeoLivis Gym — Admin Club front desk"> <img src="portfolio/images/neogym-f-member360.webp" width="420" alt="NeoLivis Gym — member 360 file">

**Member Portal (real screenshot, demo data):**

<img src="portfolio/images/neogym-f-memberapp.webp" width="300" alt="NeoLivis Gym — Member Portal app">

Software for gyms and studios: front desk with QR check-in, member 360° file, memberships and freezes, class planning, invoices with Swiss QR-bill, accounting periods, reports, staff and rota, smart lockers, a member app (PWA), **and since December 2026 two CRMs**: a club CRM (lead board, follow-up tasks, funnel report) and the NeoLivis sales CRM.
- Laravel 12, Filament 4, PostgreSQL with **row-level security**: every club's data is separated in the database itself.
- 9 roles and about 90 permissions checked on the server, branch scope, two-factor sign-in for sensitive roles.
- 5 languages (FR, DE, IT, EN, FA). **784 automated tests**, browser checks with accessibility audits.
- Status: **v0.15 + CRM**, pilot with a Swiss club in preparation. [Guided tour](portfolio/gym-saas.md) · [version history](history/README.md#neolivis-gym)

### Kaavoosh — Persian search engine
<img src="images/kaavoosh-home.svg" width="640" alt="Kaavoosh — Iranian theme home (real screenshot)">
<img src="images/kaavoosh-home-mobile.svg" width="300" alt="Kaavoosh — Iranian theme mobile (real screenshot)">

A search engine for Iranian businesses, services and content, built to run on a server inside Iran and keep working when international connectivity is cut: **own crawler, own Tantivy (BM25) index and ranking**, a dedicated Persian language module, business listings managed by their owners, webmaster tools, SMS sign-in and an admin panel.
- Python 3.12, FastAPI + Jinja2 (server-rendered, RTL, PWA), PostgreSQL 16, Docker.
- Hardened crawler (SSRF and XML-bomb protection, per-domain limits). Interface in 13 languages.
- Status: **v0.9.6 LIVE at kaavoosh.ir** (deployed 27 Dec 2026): Iranian lapis/turquoise/gold theme, responsive low-literacy-friendly interface in 13 languages, business registration without login pending moderation, image/video/news search, admin panel with business approval, tickets and CRM. Intent-aware ranking hard-excludes wrong categories (e.g. electricians for computer repair), counts/pagination are consistent, and the crawler now claims service/restaurant category pages first with queue visibility. Live check 27 Dec 2026: 3,473 indexed pages, 9,845 images, 146 videos, 38 news items, 0 businesses — no fake businesses or statistics; some service/restaurant queries are still honestly empty while the index grows. E-mail/SMS/messenger providers are not yet connected and are shown honestly. [Version history](history/README.md#kaavoosh)

![Kaavoosh mobile v0.8.0](images/kaavoosh-home-390-v080.svg)

*Kaavoosh mobile home (screenshot from v0.8.0; v0.9.6 live).*

![Kaavoosh tablet v0.8.0](images/kaavoosh-home-768-v080.svg)

*Kaavoosh tablet home, v0.8.0 live.*

### Woman · Life · Freedom — news, memorial and human-rights archive
<a href="https://freedomwoman.neocities.org/en/index.html"><img src="images/freedomwoman-banner.svg" width="420" alt="Woman, Life, Freedom"></a>

A non-commercial, multilingual site (Persian, Arabic, English, French, German) that remembers the people killed since September 2022 and documents human-rights cases in Iran — verified, respectful of families. Designed, written and compiled with **Robabeh Kamali Ardakani**. Public repository: [freedomwoman-site](https://github.com/neolivis-coder/freedomwoman-site) · [Visit the site](https://freedomwoman.neocities.org/en/index.html)

### Neo Estate — real-estate platform
<a href="https://real.likenic.com/"><img src="images/estate-desktop.webp" width="420" alt="Neo Estate"></a>

Rentals, sales, short stays and building works on quote; verified listings, multi-branch agencies, a sign-up path per account type, 4 languages, two pilot markets (Lausanne CHF, Montréal CAD). [Guided tour](portfolio/real-estate.md) · [Demo](https://real.likenic.com/)

## Websites and WordPress products

Each product is a theme (the look) plus a plugin (the features), editable in Elementor, multilingual and installable as an app.

| Product | What it does | Status |
|---|---|---|
| [LikeServic Restaurant](portfolio/restaurant.md) | QR table ordering, takeaway, bookings, kitchen tickets, waiting screen | Live at [Restaurant Karun](https://restaurant-karun.ch/) |
| [LikeServic Gym Network](portfolio/gym-network.md) | A brand site plus one site per gym: memberships, classes, members | Live at [GoldGym](https://goldgym.ch/) |
| [Goldphone / Neo Mobile](portfolio/mobile-store.md) | Phone shop: accessories by model, checked second-hand phones, repairs, trade-in; 5 languages | Demo ([mob.likenic.com](https://mob.likenic.com/)), first client Goldphone, Lausanne |
| [LikeServic Market](portfolio/likeservic-market.md) | Grocery and speciality shop: 5 languages, Odoo stock and invoices, regular orders; two finished shops, Ariana and Neo Bazar | Demo v1.4.0 |
| [LikeServic Gift](portfolio/gift-shop.md) | Swiss souvenir shop: gift ideas, custom boxes, trade accounts, printable catalogue; 5 languages incl. Arabic | Demo v2.1 |
| [LikeServic Pharmacy](portfolio/pharmacy.md) | Medicine search with confirmed stock, prescription upload, delivery | Demo |
| [LikeServic Medic](portfolio/medical-practice.md) | Online booking, doctor directory, patient area, reminders | Demo |
| [LikeServic Medica](portfolio/aesthetic-clinic.md) | Aesthetic clinics: treatments, programmes, appointment requests | Demo |
| [Sense Med](portfolio/surgery-practice.md) | Surgery practices: specialties, patient journey, appointments | Demo |
| [LikeServic Salon](portfolio/barbershop.md) | Hair and barber shops: booking, live queue, waiting list | In development |
| [NEO Market](https://shop.likenic.com/) | Persian grocery online, B2B orders for restaurants, freight Iran → Switzerland | In progress |
| [NeoLivis](https://neolivis.com/) | Our studio site: 6 languages, live demo builder, catalogue, expert directory, job board, own chat | Live (development site) |


## Complete WordPress catalogue — every theme and plugin

Every product below is a real theme/plugin I wrote. Screenshots are real screens of the live site or demo (fictitious demo data, no personal data). Source code stays private; installations are set up per client.

### LikeServic Restaurant

<img src="portfolio/images/karun-desktop.webp" width="420" alt="LikeServic Restaurant — real screenshot">

Restaurants: QR table ordering, takeaway, bookings, kitchen tickets. **Status:** Live — Restaurant Karun

| Theme / plugin | Version |
|---|---|
| Theme likeservic + child | 3.0.3 |
| Plugin likeservic-restaurant | 1.3.3 |

### LikeServic Gym Network

<img src="portfolio/images/goldgym-desktop.webp" width="420" alt="LikeServic Gym Network — real screenshot">

Fitness chains: brand site plus one site per gym, memberships and classes. **Status:** Live — GoldGym

| Theme / plugin | Version |
|---|---|
| Tailored network installation (WooCommerce) | — |

### Goldphone / Neo Mobile

<img src="portfolio/images/mob-desktop.webp" width="420" alt="Goldphone / Neo Mobile — real screenshot">

Phone shops: accessories by model, checked used phones, repairs, trade-in; 5 languages. **Status:** Demo; first client Goldphone

| Theme / plugin | Version |
|---|---|
| Theme goldphone + goldphone-child | 1.0.0 |
| Plugin gp-core / Neo Mobile Core | 1.0.0 |
| Mobile Retail theme + core (staging line) | — |

### LikeServic Market

<img src="portfolio/images/market-desktop.webp" width="420" alt="LikeServic Market — Neo Bazar"> <img src="portfolio/images/market-ariana-home.webp" width="420" alt="LikeServic Market — Ariana">

Food and speciality shops: one product, two finished shops, Odoo stock and invoices; 5 languages. **Status:** Demo v1.4.0

| Theme / plugin | Version |
|---|---|
| Theme likeservic-market + ariana / neobazar | 1.4.0 |
| Plugin likeservic-market | 1.4.0 |
| Plugin likeservic-orders | 1.0.0 |

### LikeServic Gift

<img src="portfolio/images/gift-desktop.webp" width="420" alt="LikeServic Gift — real screenshot">

Swiss souvenir shops: catalogue, gift finder, custom boxes, trade area; 5 languages. **Status:** Demo v2.1

| Theme / plugin | Version |
|---|---|
| Theme likeservic-gift-child | 2.0.3 |
| Plugin likeservic-gift | 2.1.0 |

### LikeServic Pharmacy

<img src="portfolio/images/pharm-desktop.webp" width="420" alt="LikeServic Pharmacy — real screenshot">

Pharmacies: confirmed stock, prescription upload, delivery, professional accounts. **Status:** Demo

| Theme / plugin | Version |
|---|---|
| Theme likeservic-pharmacy-child | 1.0.0 |
| Plugin likeservic-pharmacy | 1.5.0 |

### LikeServic Medic

<img src="portfolio/images/clinic-desktop.webp" width="420" alt="LikeServic Medic — real screenshot">

Medical practices: online booking, doctor directory, patient area, reminders. **Status:** Demo

| Theme / plugin | Version |
|---|---|
| Theme likeservic-medica + child | 1.4.0 |
| Plugin likeservic-medic | 1.4.0 |

### LikeServic Medica

<img src="portfolio/images/beauty-desktop.webp" width="420" alt="LikeServic Medica — real screenshot">

Aesthetic clinics: treatment finder, programmes, appointment requests. **Status:** Demo

| Theme / plugin | Version |
|---|---|
| Theme ls-clinique | 1.7.1 |
| Plugin likeservic-medica | 1.7.1 |

### Sense Med

<img src="portfolio/images/med-desktop.webp" width="420" alt="Sense Med — real screenshot">

Surgery practices: specialties, patient journey, appointments. **Status:** Demo

| Theme / plugin | Version |
|---|---|
| Theme sense-med + child | 1.0.0 |
| Plugin sense-core | 1.0.4 |

### LikeServic Salon

<img src="portfolio/images/salon-desktop.webp" width="420" alt="LikeServic Salon — real screenshot">

Hair and barber shops: booking, live queue, waiting list, agenda. **Status:** In development (0.11.1)

| Theme / plugin | Version |
|---|---|
| Theme ls-salon + child | 0.11.1 |
| Plugin likeservic-salon | 0.11.1 |

### NEO Market / NEO Store

<img src="images/store-desktop.webp" width="420" alt="NEO Market / NEO Store — real screenshot">

Persian grocery, B2B orders, Iran→Switzerland freight. **Status:** In progress

| Theme / plugin | Version |
|---|---|
| Theme neo-store + child | — |
| Plugins neo-core, neo-cargo, neo-chat, neo-elementor, neo-odoo | — |

### Neo Estate

<img src="portfolio/images/estate-desktop.webp" width="420" alt="Neo Estate — real screenshot">

Real estate: verified listings, rentals, sales, short stays, works on quote. **Status:** Demo / pilot Lausanne & Montréal

| Theme / plugin | Version |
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

Studio site: catalogue, demo builder, experts, jobs, chat, licensing; 6 languages. **Status:** Live development site

| Theme / plugin | Version |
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

IT and digital services brand site in Europe. **Status:** Live

| Theme / plugin | Version |
|---|---|
| Theme likeservic-theme | 1.4.2 |

## Gallery

<a href="https://real.likenic.com/"><img src="images/estate-desktop.webp" width="250" alt="Neo Estate (demo)"></a>
<a href="https://restaurant-karun.ch/"><img src="images/karun-desktop.webp" width="250" alt="Restaurant Karun"></a>
<a href="https://goldgym.ch/"><img src="images/goldgym-desktop.webp" width="250" alt="GoldGym"></a>
<a href="https://mob.likenic.com/"><img src="images/mob-desktop.webp" width="250" alt="Neo Mobile (demo)"></a>
<a href="https://gif.likenic.com/"><img src="images/gift-desktop.webp" width="250" alt="LikeServic Gift (demo)"></a>
<a href="https://pharm.likenic.com/"><img src="images/pharm-desktop.webp" width="250" alt="Pharmacy (demo)"></a>
<a href="https://clinic.likenic.com/"><img src="images/clinic-desktop.webp" width="250" alt="Medical practice (demo)"></a>
<a href="https://beuti.likenic.com/"><img src="images/beauty-desktop.webp" width="250" alt="Aesthetic clinic (demo)"></a>
<a href="https://med.likenic.com/"><img src="images/med-desktop.webp" width="250" alt="Surgery practice (demo)"></a>
<a href="https://shop.likenic.com/"><img src="images/store-desktop.webp" width="250" alt="NEO Market (demo)"></a>
<a href="https://neolivis.com/"><img src="images/neolivis-desktop.webp" width="250" alt="NeoLivis"></a>
<a href="https://likeservic.com/"><img src="images/likeservic-desktop.webp" width="250" alt="LikeServic"></a>

Restaurant Karun and GoldGym are live client sites. The other sites are demos with fictitious names, addresses and people.

## How I work

- **Security by design:** server-side permissions, database-level separation between clients, two-factor sign-in for administrators, security review before every release, no secrets in code.
- **Tested:** an automated test for every fix, browser checks on desktop and phone, accessibility audits (WCAG A/AA).
- **Multilingual for real:** right-to-left (Persian, Arabic) everywhere; each language written for its readers.
- **Privacy:** Swiss nLPD and EU GDPR in mind — data minimisation, retention periods, consent recorded per channel.
- **Hosting:** European servers via LikeNic. Remote work possible. Contact: **neolivis@gmail.com** · [likeservic.com](https://likeservic.com/)
