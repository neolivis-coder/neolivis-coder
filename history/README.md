<p align="center"><b>English</b> · <a href="README.fr.md">Français</a> · <a href="README.fa.md">فارسی</a></p>

# Project history — every version, from the first commit to today

Figures come from the Git history of each repository (state 26 December 2026). Dates are when a change was merged into the main line. Repositories marked *private* keep their code closed; this page only describes what changed.

| Project | Repository | First commit | Commits | Merged pull requests | Current version |
|---|---|---|---|---|---|
| [NeoLivis Gym](#neolivis-gym) | private | 16 Nov 2026 | 359 | 22 | 0.15 + CRM |
| [Kaavoosh](#kaavoosh) | private | 19 Nov 2026 | — | 4 | 0.6.0 live |
| [Woman · Life · Freedom](#woman--life--freedom) | [public](https://github.com/neolivis-coder/freedomwoman-site) | 23 Dec 2026 | 58 | — | daily updates |
| [NeoLivis platform](#neolivis-platform) | private | 2 Nov 2026 | 169 | — | core 0.11 |
| [NeoLivis products](#neolivis-products) | private | 9 Nov 2026 | 14 | 1 | 16 themes and plugins |
| [Goldphone / Neo Mobile](#goldphone--neo-mobile) | private | 23 Nov 2026 | 33 | — | 1.0 |
| [Neo Estate](#neo-estate) | private | 27 Nov 2026 | 27 | — | installer 0.5 |
| [LikeServic Market](../portfolio/likeservic-market.md) | private | 1 Jan 2027 | 10 | — | 1.5.0 |
| [This profile](#this-profile) | public | 8 Nov 2026 | 77 | — | — |

## NeoLivis Gym

Club management software (Laravel 12, Filament 4, PostgreSQL with row-level security).

| Date | Version / merge | What changed |
|---|---|---|
| 30 Nov 2026 | **v0.3** (PR #1) | First working app: clubs, members, memberships, front desk, classes, invoices; user-friendly workspace; local and test set-up |
| 6 Dec 2026 | **v0.4 – v0.8** (PR #2) | Modules (shop, wellness, staff, marketing, documents), security hardening, role dashboards, two skins (tiles and ribbon), Member 360° file |
| 7 Dec 2026 | PR #3 | Developer credit |
| 20 Dec 2026 | **v0.9 – v0.11** (PR #4) | Pilot hardening, contracts and documents, dunning, bank statements (camt.054) draft, country packs, third skin |
| 20 Dec 2026 | **v0.11.1** (PR #5, #7, #8) | Two-factor set-up outside a club, change-password button |
| 23 Dec 2026 | **v0.12** (PR #9) | Owner acceptance rounds 1–3: accounting periods, product website with subscription requests, security fixes |
| 23 Dec 2026 | **v0.13.0** (PR #10 – #14) | Fixes from an independent retest; dependency exception documented with an end date; leaner CI |
| 24 Dec 2026 | **QA6, QA7** (PR #15, #16) | Live-audit and full-test fixes: devices, membership eligibility, annual billing, gallery, member card, presence |
| 24 Dec 2026 | **v0.14.0** (PR #17) | Release |
| 24 Dec 2026 | **v0.15.0** (PR #18) | Member experience: invitations, self-renewal, support requests, notifications, reception verdict band; performance and backup-restore drills |
| 24 Dec 2026 | **CRM phase 1** (PR #19) | Club CRM: lead pipeline board, lead page, follow-up tasks, dashboard widget, funnel report, member follow-up tab, new automations |
| 26 Dec 2026 | Pilot fixes (PR #20) | From the pilot test report: desk card after the last trial entry, trial not in the sale list, member export for managers only, error pages with a way back |
| 26 Dec 2026 | CRM phase 1 review (PR #21) | Security review fixes: branch scope for duplicates, erasure clears task notes, tasks follow the member's branch |
| 26 Dec 2026 | **CRM phase 2** (PR #22) | NeoLivis sales CRM in the platform panel: deal stages, owners, value, tasks, sales report; strict separation from club data; 24-month clean-up of old requests now effective |

**Not changed on purpose:** no real e-mail/SMS/WhatsApp sending yet (simulated and labelled until a provider is chosen); online payment stays in simulation until a payment provider contract exists.

## Kaavoosh

Persian search engine (Python 3.12, FastAPI, Tantivy, PostgreSQL 16).

| Date | Version / merge | What changed |
|---|---|---|
| 20 Nov 2026 | **0.1.0** (MVP) | 23-table database, Persian language processing, crawler (robots.txt, sitemaps, duplicates), Tantivy BM25 index and explainable ranking, advanced search operators, business listings with opening hours, SMS sign-in, two-factor for admins, webmaster tools, admin panel, Docker set-up and encrypted backups |
| 25 Dec 2026 | **0.2.1** + crawler hardening (PR #1) | Central safe HTTP client (SSRF and DNS-rebinding protection), streaming sitemaps with XML-bomb protection, per-domain limits, crawler control panel, production configuration guards |
| 26 Dec 2026 | **0.3.0** (PR #1) | Crawler starts and seeds itself; design upgrade |
| 26 Dec 2026 | **0.4.0** (PR #2, #3) | Easier design, public business registration, interface in 13 languages, responsive sign-in, archive and media |
| 24 Dec 2026 | **0.7.0** (separate line, not yet merged) | Full redesign, step-by-step listing form, owner dashboard — being reconciled with the 0.4 line |
| 26 Dec 2026 | **0.5.0–0.6.0** (PR #3, #4) | Responsive design, e-mail/phone registration, national/postal code checks, business cards with call/directions/open-closed, category archive with custom categories, real image/video search, admin panel with approval, tickets and CRM, secure admin sign-in, creator credit; then beautification, truly responsive search box and AA contrast — merged and deployed live. Unchanged: e-mail/SMS providers still to choose, so sending stays honestly queued/disabled |

**Design choices kept since 0.1:** Tantivy instead of a separate search server, server-rendered pages instead of a JavaScript framework, own Persian module instead of a heavy library — fewer moving parts and lower memory on a server in Iran.

## Woman · Life · Freedom

Multilingual news site, memorial and human-rights archive (static site, Persian, Arabic, English, French, German).

| Date | What changed |
|---|---|
| 23 Dec 2026 | Repository created, automatic publishing to Neocities with a deploy check |
| 24 Dec 2026 | Design refresh (new theme and interactions) and the first daily news updates |
| 25 Dec 2026 | Multilingual README, contributing guide and banner |
| 26 Dec 2026 | Daily news update, cleaner page metadata |

## NeoLivis platform

Studio website on WordPress, WooCommerce and Elementor, six languages.

| Date | Version | What changed |
|---|---|---|
| 2 Nov 2026 | child theme 0.2 | Project start, self-hosted fonts, languages set up in one command |
| 3 Nov 2026 | — | Category translations, live demo preview on computer and phone |
| 7 Nov 2026 | core 0.7 → 0.10.6, Chat 0.1 – 0.2 | Request pipeline, own chat with files and voice, projects, expert directory, job board, seller submissions, roles, two-factor login for staff, daily backups |
| 8 Nov 2026 | **0.11.0** | Website packages paid in instalments, page cache (≈0.04 s) |
| 15 – 29 Nov 2026 | — | Portfolio demos, one page per theme and plugin (16 pages × 6 languages), filters |
| 18 – 24 Dec 2026 | — | NeoLivis Gym case page (21 screens), category pictures, Kaavoosh 0.7 and NeoLivis Gym 0.15 texts in six languages |

## NeoLivis products

Themes and plugins (restaurant, gym network, pharmacy, medical, aesthetic clinic, surgery, gift shop, phone shop, salon, gym SaaS).

| Date | What changed |
|---|---|
| 9 Nov 2026 | Product source imported from the servers (restaurant, pharmacy, medical, aesthetic clinic, surgery …) |
| 15 Nov 2026 | Documentation in English, French and Persian, a screenshot for every feature |
| 19 Nov 2026 | LikeServic Gift 1.1.5 (page cache, accessibility), then the "Swiss Premium" redesign (2.0) |
| 25 Nov 2026 | Neo Mobile (phone shop) |
| 28 – 29 Nov 2026 | Gift shop 2.1.0 (gift packs, trade accounts, printable catalogue); one section per theme and plugin |
| 6 Dec 2026 | NeoLivis Gym product pages (PR #1) |

**Open lines not yet merged:** salon/barbershop (showcase mode), mobile-retail staging, grocery store — to be reviewed and merged.

## Goldphone / Neo Mobile

Five-language phone shop for Goldphone Sàrl (Lausanne, Montreux).

| Date | What changed |
|---|---|
| 23 Nov 2026 | Core plugin, theme and "Studio", 367 phone models, repair prices, one-command installer; stock lock for single items, speed and accessibility |
| 24 Nov 2026 | Demo installer, trade-in photos, stock per shop, second skin "nova" |
| 25 Nov 2026 | Third skin "aurora", scroll-driven phone section |
| 28 – 29 Nov 2026 | Trust bar, repair table per model with time and warranty, repair certificate, six new guides in five languages |

## Neo Estate

Real-estate platform on WordPress (Lausanne CHF, Montréal CAD; 4 languages).

| Date | Version | What changed |
|---|---|---|
| 27 Nov 2026 | **0.1.0** | Platform core: listing → moderation → search → messages; stays; deployment to real.likenic.com |
| 28 Nov 2026 | installer 0.3 – 0.4, 0.2.0 | One package per module, automatic deployment for cPanel, building-works module, trust figures, 4-point verification, structured data |
| 29 Nov 2026 | installer 0.5 | Tenant file, neighbourhood pages in four languages |

## LikeServic Market

| Date | Version | New | Problems fixed |
|---|---|---|---|
| 1 Jan 2027 | **1.5.0** | Two cultural looks, Iran and Afghanistan, switched with one click. NeoLivis Bazar: a street of stalls by day or lantern light, packages you can turn, a gift box to fill. | The 1.4.0 look said too little about the culture of the shop. Some section backgrounds only appeared while scrolling. |
| 1 Jan 2027 | **1.4.0** | Odoo runs the whole sale: order confirmed and stock reserved, stock reduced on collection, invoice created; free stock returns to the site every five minutes. New look built on Persian wall niches, 141 products cut out of their background. Second shop included: NeoLivis Bazar, with its own logo and packaging. | Two near-identical e-mail addresses could be matched to one customer. Products Odoo does not count showed as sold out. Shown stock ignored reserved pieces. A tax mismatch could reach the accounts; such an order now stays a quotation. |
| 1 Jan 2027 | **1.3.0** | Every product has its own form (dried, fried, cooked…), packaging and description in five languages; filter by form; a “not to be confused with” block. | Similar products shared one basket and could be mistaken for each other; duplicate names. |
| 1 Jan 2027 | **1.2.0** | Real product photos everywhere, with per-product framing. | Drawn dishes did not show what is actually sold; photos carrying another shop’s mark. |
| 1 Jan 2027 | **1.1.0** | Festive tables, “order again”, share images, post and flyer generator. | Heavy pages; tracking cookies set by default by the shop software. |
| 1 Jan 2027 | **1.0.0** | First version: own theme and plugins, five languages, 219 products, regular and special orders, trade accounts, chat, installable app, licence per domain. | — |

_Every update is added to this table._

## This profile

| Date | What changed |
|---|---|
| 8 – 15 Nov 2026 | Introduction, product overview, gallery, guided tours in EN/FR/FA |
| 18 – 29 Nov 2026 | Salon, Neo Mobile, Neo Estate tours; table of themes and plugins |
| 1 – 17 Dec 2026 | NeoLivis Gym tour and videos (social media material kept in `social/`) |
| 26 Dec 2026 | New layout in English, French and Persian; Kaavoosh and Woman·Life·Freedom added; this history page |
