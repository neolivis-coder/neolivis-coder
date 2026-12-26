<p align="center"><b>English</b> · <a href="README.fr.md">Français</a> · <a href="README.fa.md">فارسی</a></p>

# Morteza Delavar — software engineer & web developer

IT engineer and web developer in the canton of Vaud, Switzerland. I design and build **business software, a search engine and web platforms** end to end: product idea, data model, security, multilingual interface, tests, deployment and support.

**NeoLivis** · products and web projects — [neo.likenic.com](https://neo.likenic.com/) · **LikeServic** · IT and digital services in Europe — [likeservic.com](https://likeservic.com/) · **LikeNic** · hosting, domains and servers — [likenic.com](https://likenic.com/)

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

Software for gyms and studios: front desk with QR check-in, member 360° file, memberships and freezes, class planning, invoices with Swiss QR-bill, accounting periods, reports, staff and rota, smart lockers, a member app (PWA), **and since December 2026 two CRMs**: a club CRM (lead board, follow-up tasks, funnel report) and the NeoLivis sales CRM.
- Laravel 12, Filament 4, PostgreSQL with **row-level security**: every club's data is separated in the database itself.
- 9 roles and about 90 permissions checked on the server, branch scope, two-factor sign-in for sensitive roles.
- 5 languages (FR, DE, IT, EN, FA). **784 automated tests**, browser checks with accessibility audits.
- Status: **v0.15 + CRM**, pilot with a Swiss club in preparation. [Guided tour](portfolio/gym-saas.md) · [version history](history/README.md#neolivis-gym)

### Kaavoosh — Persian search engine
<img src="images/kaavoosh-banner.svg" width="420" alt="Kaavoosh — Persian search engine">

A search engine for Iranian businesses, services and content, built to run on a server inside Iran and keep working when international connectivity is cut: **own crawler, own Tantivy (BM25) index and ranking**, a dedicated Persian language module, business listings managed by their owners, webmaster tools, SMS sign-in and an admin panel.
- Python 3.12, FastAPI + Jinja2 (server-rendered, RTL, PWA), PostgreSQL 16, Docker.
- Hardened crawler (SSRF and XML-bomb protection, per-domain limits). Interface in 13 languages.
- Status: **v0.5.0** live at kaavoosh.ir (merged and deployed 26 Dec 2026): responsive layouts, e-mail/phone registration, category archive, image/video search, admin panel with business approval, tickets and CRM; crawler active and index growing from zero, no fake businesses or statistics. v0.6.0 beautification merged; live deployment is a separate step. [Version history](history/README.md#kaavoosh)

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
| [LikeServic Gift](portfolio/gift-shop.md) | Swiss souvenir shop: gift ideas, custom boxes, trade accounts, printable catalogue; 5 languages incl. Arabic | Demo v2.1 |
| [LikeServic Pharmacy](portfolio/pharmacy.md) | Medicine search with confirmed stock, prescription upload, delivery | Demo |
| [LikeServic Medic](portfolio/medical-practice.md) | Online booking, doctor directory, patient area, reminders | Demo |
| [LikeServic Medica](portfolio/aesthetic-clinic.md) | Aesthetic clinics: treatments, programmes, appointment requests | Demo |
| [Sense Med](portfolio/surgery-practice.md) | Surgery practices: specialties, patient journey, appointments | Demo |
| [LikeServic Salon](portfolio/barbershop.md) | Hair and barber shops: booking, live queue, waiting list | In development |
| [NEO Market](https://shop.likenic.com/) | Persian grocery online, B2B orders for restaurants, freight Iran → Switzerland | In progress |
| [NeoLivis](https://neo.likenic.com/) | Our studio site: 6 languages, live demo builder, catalogue, expert directory, job board, own chat | Live (development site) |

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
<a href="https://neo.likenic.com/"><img src="images/neolivis-desktop.webp" width="250" alt="NeoLivis"></a>
<a href="https://likeservic.com/"><img src="images/likeservic-desktop.webp" width="250" alt="LikeServic"></a>

Restaurant Karun and GoldGym are live client sites. The other sites are demos with fictitious names, addresses and people.

## How I work

- **Security by design:** server-side permissions, database-level separation between clients, two-factor sign-in for administrators, security review before every release, no secrets in code.
- **Tested:** an automated test for every fix, browser checks on desktop and phone, accessibility audits (WCAG A/AA).
- **Multilingual for real:** right-to-left (Persian, Arabic) everywhere; each language written for its readers.
- **Privacy:** Swiss nLPD and EU GDPR in mind — data minimisation, retention periods, consent recorded per channel.
- **Hosting:** European servers via LikeNic. Remote work possible. Contact: **neolivis@gmail.com** · [likeservic.com](https://likeservic.com/)
