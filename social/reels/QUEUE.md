# Reels queue (Instagram)
One line per reel: file | account to publish | collaborator | label. Move a line to "Published" with date and media id after publishing.

**Music rule (Morteza, 28 Nov 2026):** every reel must have background music. All files in this folder now carry original synthesized music (social/music/synth.py, no copyright). For any NEW reel: generate with `python3 social/music/synth.py track.wav <seconds>` and mux with ffmpeg (`-map 0:v -map 1:a -c:v copy -c:a aac -shortest`) before publishing. Never use copyrighted songs.

LANGUAGE PLAN (Morteza, 1 Dec 2026 — replaces FR/FA day alternation): all VIDEOS on-screen French + English. neolivis = French first + English. like.servic Instagram = Persian first + short English/French. TikTok/YouTube/LinkedIn = French + English (foreign clients).
(old) Last language day: FR 2026-12-01
Instagram cadence (Morteza, 1 Dec 2026): BOTH accounts every day, formats swap daily.
Last feed: 2026-12-18 reels (Christmas look): like.servic Neo Mobile FA, neolivis NeoLivis Gym EN.
Note: Trial Reels refused on neolivis (too few followers) → publish normal reels there for now.

## Queue
- ../fun/toon-imprimante.mp4 | like.servic | - | fun cartoon (FR+EN)
- reel-pharm.mp4 | like.servic | neolivis.ch | demo
- reel-clinic.mp4 | like.servic | neolivis.ch | demo
- reel-shop.mp4 | neolivis.ch | - | demo
- reel-beauty.mp4 | like.servic | neolivis.ch | demo
- reel-mob.mp4 | neolivis.ch | - | demo
- reel-med.mp4 | like.servic | - | demo
- reel-neolivis.mp4 | neolivis.ch | like.servic | own site

## Published
- 2026-12-01 reel-goldgym.mp4 | neolivis.ch | FA caption, tag like.servic (normal reel; trial refused) | media 18660463588058401 https://www.instagram.com/reel/Dgak4A0B_FU/
- 2026-11-28 reel-neoestate.mp4 | like.servic | tag neolivis.ch (video posts cannot be Collab via API) | media 17985394704067505
- 2026-11-28 reel-karun.mp4 | neolivis.ch | tag like.servic | media 18126049490516398

## Images (single posts)
- 2026-12-11 neolivis.ch + collab like.servic | « Votre équipe parle 5 langues ? Le logiciel aussi. » (NeoLivis Gym multilingue, FR+EN) | social/2026-12-11/neolivis-multilingue.jpg | media 18102031892115449
- 2026-12-11 like.servic | « دامنهٔ سایتت: .ch یا .com؟ » (domain tip, FA+EN) | social/2026-12-11/likeservic-domaine-ch-com.jpg | media 18232831000335354
- 2026-12-09 neolivis | social/2026-12-09/neolivis-shift-report.jpg (rapport de fin de service, FR+EN, no collab) | media 18002089581056981
- 2026-12-09 like.servic | social/2026-12-09/likeservic-karun.jpg (real project Restaurant Karun, FA+EN, collab neolivis.ch) | media 18113882527915691
- 2026-12-07 neolivis.ch + collab like.servic | « NeoLivis Gym : votre salle, en un écran » (lancement logiciel, en développement) | social/2026-12-07/neolivis-gym.jpg | media 18076711253786422
- 2026-12-07 like.servic | « سایت حرفه‌ای در ۳ قدم، از راه دور » (processus à distance) | social/2026-12-07/likeservic-3-etapes.jpg | media 18140217913746902

## Carousels
- 2026-12-12 neolivis.ch + collab like.servic | « Un écran pour chacun » (réception, coach, membre, site du club; QR flouté) | social/2026-12-12/neolivis-un-ecran-chacun-1..6.jpg | media 18117024752629418
- 2026-12-12 like.servic | « ۵ کار ساده برای امنیت کامپیوترهای کسب‌وکارت » (IT tips, FA) | social/2026-12-12/likeservic-securite-it-1..5.jpg | media 18113410916253156
- 2026-12-10 neolivis.ch + collab like.servic | « 5 signes qu’il vous faut un thème sur mesure » (WordPress, FR+EN) | social/2026-12-10/neolivis-wp-theme-1..5.jpg | media 17921618730539678
- 2026-12-10 like.servic | « سایت Gold Gym: ۵ باشگاه، یک سایت » (real project, FA+EN) | social/2026-12-10/likeservic-goldgym-1..5.jpg | media 18233955319333861
- 2026-12-08 neolivis.ch | « NeoLivis Gym v0.7 : 5 nouveautés » (accueil v2, 360°, membres à risque, mensualités, payeurs; captures démo fictive) | social/2026-12-08/neolivis-v07-1..6.jpg | media 18146279509617794
- 2026-12-08 like.servic + collab neolivis.ch | « ۴ سؤالی که همه قبل از سفارش سایت می‌پرسند » (FAQ) | social/2026-12-08/likeservic-faq-1..6.jpg | media 18173599531477365
- 2026-12-01 « Instagram ne suffit pas » (4 raisons d'avoir un site) | like.servic + collab neolivis.ch | FR day | social/2026-12-01/carousel-1..6.jpg | media 18048302594837156 https://www.instagram.com/p/DgagJ1RDjk7/

## Stories
- 2026-12-13 like.servic | social/2026-12-13/story-likeservic-goldgym-mobile.jpg (Gold Gym on mobile, FA only) | media 18181713520455103 → next: neolivis
- 2026-12-12 neolivis | social/2026-12-12/story-neolivis.jpg (un écran pour chacun) | media 18113512694258147 → next: like.servic
- 2026-12-11 like.servic | social/2026-12-11/story-likeservic.jpg (.ch vs .com) | media 18034265675923748 → next: neolivis
- 2026-12-10 neolivis | social/2026-12-10/story-neolivis.jpg (WordPress carousel) | media 18167291848497717 → next: like.servic
- 2026-12-09 like.servic | social/2026-12-09/story-likeservic.jpg (Karun, points to new post) | media 18502962235110869 → next: neolivis
- 2026-12-08 neolivis | social/2026-12-08/story-neolivis.jpg (v0.7, renvoi vers le carrousel) | media 17953008387362600 → next: like.servic
- 2026-12-07 like.servic | social/2026-12-07/story-likeservic.jpg (NeoLivis Gym, renvoi vers @neolivis.ch) | media 17929881585201317
- 2026-12-01 neolivis | story-neolivis.jpg (renvoi vers le carrousel @like.servic) | media 17971947519248601

## LinkedIn (Buffer channel 6b0f0f3b8541f09ecb0d32ca, Mon/Wed/Fri, French)
- 2026-12-11 Fri | NeoLivis Gym multilingue (FR+EN) | image neolivis-multilingue.jpg | Buffer 6b1c31195a8f2d12c7024476, type picture, sent → next: Mon 2026-12-14
- 2026-12-09 Wed | rapport de fin de service v0.7 (FR+EN) | image neolivis-shift-report.jpg | Buffer 6b198efd411db57b270ec84f, type picture, sent → next: Fri 2026-12-11
- 2026-12-07 | NeoLivis Gym (présentation) | Buffer 6b16fe53fcd998d702020825 | https://www.linkedin.com/feed/update/urn:li:share:7535776021787205632 | NOTE: Buffer returned type "text" → images probably not attached

## TikTok photo posts (Buffer)
- 2026-12-12 | neolivis-un-ecran-chacun-1.jpg | Buffer 6b1d832a2013e0165b01ca88, type picture, sent
- 2026-12-11 | neolivis-multilingue.jpg (FR+EN) | Buffer 6b1c30ff69f5e3822f0d54d7, type picture, sent
- 2026-12-10 | likeservic-goldgym-1.jpg (Gold Gym real project, FR+EN) | Buffer 6b1adfcced521b767f070aea, type picture, sent
- 2026-12-09 | neolivis-shift-report.jpg (FR+EN) | Buffer 6b198ee47fe45df8a70cdbb7, type picture, sent
- 2026-12-08 | neolivis-v07-1.jpg | Buffer 6b183d7d3f7ac3353f0d3f63 (type picture, sent)
- 2026-12-07 | neolivis-gym.jpg | Buffer 6b16fe69df91c1f5a404c6ba (type picture)

## NeoLivis TikTok (manual, posted by Morteza)
- 2026-12-07 | NeoLivis Gym « Le membre arrive. Il scanne. C'est tout. » (5 photos 1080x1920, QR démo flouté) | social/2026-12-07/tiktok-neolivis/slide-1..5.jpg
- 2026-12-07 | VIDEO (asked by Morteza) neolivis-gym-tour.mp4, 91 s, 13 scenes, English voice (Piper en-us-lessac, open source), FR titles + EN captions, original music | social/2026-12-07/tiktok-neolivis/neolivis-gym-tour.mp4
- 2026-12-07 | VIDEO FR (asked by Morteza) neolivis-gym-visite-fr.mp4, 4 min 10 s, 25 scenes, French voice (Piper fr-siwis, open source), full tour + security + status | social/2026-12-07/tiktok-neolivis/neolivis-gym-visite-fr.mp4
- 2026-12-07 | VIDEO FA (asked by Morteza) neolivis-gym-fa-matn.mp4, 5 min 25 s, 28 scenes incl. 6-step workflow, Persian on-screen text + music, NO voice (Persian TTS run blocked in this environment); script: matn-farsi-narration.txt | social/2026-12-07/tiktok-neolivis/
- 2026-12-08 · NeoLivis TikTok (manual) · v0.7 what's new — 3 tutorial videos FR/EN/FA: social/2026-12-08/videos-v0.7/ (captions in CAPTIONS.md)
- 2026-12-08 | VIDEO 57 s FR voice (asked by Morteza) v0.7 teaser + bio | social/2026-12-08/tiktok-neolivis/neolivis-gym-v0.7-tiktok-1min-FR.mp4, POST.md
- 2026-12-09 | VIDEO 53 s FR voice (asked by Morteza) « Une journée à l'accueil » (entrée, refus, vente, encaissement, fin de service) | social/2026-12-09/tiktok-neolivis/neolivis-gym-journee-accueil-FR.mp4, POST.md
- 2026-12-10 | PHOTOS (asked by Morteza) « Qui va partir ce mois-ci ? » 5 slides 1080x1920 (membres à risque, fréquentation, À traiter) | social/2026-12-10/tiktok-neolivis/slide-1..5.jpg, POST.md
- 2026-12-11 | VIDEO 49 s FR voice (asked by Morteza) « Qui paie l'abonnement ? » (organisations payeuses, mensualités) | social/2026-12-11/tiktok-neolivis/neolivis-gym-qui-paie-FR.mp4, POST.md
- 2026-12-13 | PHOTOS FR (asked by Morteza) « Quand votre salle est-elle pleine ? » heures de pointe, affluence prévue, calendrier | social/2026-12-13/tiktok-neolivis/slide-1..5.jpg, POST.md


## Project rotation (rules of 12 Dec 2026: one project per post, image language = caption language; feed Mon/Wed/Fri)
like.servic order FA → FR → EN · neolivis FR → EN · next like.servic language: FR · next neolivis language: FR (after 18 Dec)
- like.servic already featured: karun (2026-12-09 FA single), goldgym (2026-12-10 FA carousel), estate (2026-11-28 reel), store (2026-12-02 reel), clinic (2026-12-03 reel)
- like.servic never featured yet: med (Sense Med) (pharm 14 EN, salon 15 FA, beauty 16 FR, gift 17 EN, mob 18 FA)
- neolivis already featured: NeoLivis Gym launch, v0.7, shift report, multilingual, one screen per role; WordPress custom theme tips (2026-12-10)
- neolivis next ideas: member 360 + members at risk, billing/payers + instalments, timetable/booking, reports/POS, Neo Estate platform, WordPress plugins
- @neolivis TikTok (manual): QR check-in, tours, v0.7, day at front desk, members at risk, payers


## Weekly reach notes (to judge the Mon/Wed/Fri cadence)
- Baseline, daily posting 7–12 Dec 2026 (Windsor reach on 13 Dec): like.servic 55, 36, 41, 31, 48, 25 → avg ≈39/post. neolivis 32, 1, 1, 14, 27, 15 → avg ≈15; with collab like.servic (7, 10, 11, 12 Dec) avg ≈22, without collab (8, 9 Dec) 1.

## Reels (video, from 13 Dec — daily, with music)
- 2026-12-13 like.servic — Showreel « 12 produits web » FR, 53 s, music, social/2026-12-13/reel/showreel-12-produits-FR.mp4 (create_video_post OK; call timed out but action history shows succeeded).
- 2026-12-13 neolivis — same showreel, FR caption, user_tag like.servic — media 18028881734949844.
- 2026-12-13 Story neolivis — showreel video — media 18120140384120027. Next story: like.servic.
- 2026-12-13 TikTok LikeServic (Buffer) — showreel VIDEO, attachment "video" → type video, status sent (first verified Buffer TikTok video).
- 2026-12-13 @neolivis TikTok (manual) — same showreel file sent to Morteza.
- Rotation note: showreel covers all projects; next single-project reels — like.servic: med / pharm / beauty / salon / mob / gift (lang EN next? rotation FA→FR→EN: last FR → next EN); neolivis: a WordPress theme+extension pair (EN).
- 2026-12-14 like.servic — Reel LikeServic Pharmacy EN, 26 s, music (social/2026-12-14/likeservic-pharmacy-EN.mp4); create_video_post timed out, action history = succeeded.
- 2026-12-14 neolivis — Reel Neo Mobile theme + Neo Mobile Core EN, 26 s — media 18128040358917606.
- 2026-12-14 Story like.servic — Pharmacy EN video — media 18112209734361591. Next story: neolivis.
- 2026-12-14 TikTok LikeServic (Buffer) — Pharmacy FR video → type video, sent.
- 2026-12-14 LinkedIn (Buffer) — Pharmacy FR video + FR text → type video, sent.
- 2026-12-14 @neolivis TikTok (manual) — Neo Mobile EN video, POST.md in social/2026-12-14/tiktok-neolivis/.
- Reach 13 Dec reels (day after): like.servic 20, neolivis 7 (neolivis non-collab images were 1–2).
- Note: synth.py uses a fixed seed → every video has the same music; vary it (seed/tempo) in coming runs.
- 2026-12-15 like.servic — Reel LikeServic Salon FA (in development), 26 s, music variant 1 — media 18114711416258448.
- 2026-12-15 neolivis — Reel LikeServic Gift theme v2.0.3 + extension v2.1.0 FR, music variant 2 (call timed out; action history = succeeded).
- 2026-12-15 Story neolivis — Gift FR video (call timed out; check history next run). Next story: like.servic.
- 2026-12-15 TikTok LikeServic (Buffer) — Salon FR video → type video, sent.
- 2026-12-15 @neolivis TikTok (manual) — Gift FR video, POST.md in social/2026-12-15/tiktok-neolivis/.
- 2026-12-15 Comments: "Love this content 😍 send this post please" by thegoldeneurope on both 14 Dec reels = promo-page spam → hidden (not deleted).
- Reach 14 Dec reels: like.servic 13, neolivis 6. synth.py now takes a 3rd arg (variant 0–4) for different music; vary it daily.
- neolivis themes+extensions featured: Neo Mobile (14 Dec EN), Gift (15 Dec FR). Next: Medic, Medica/Clinique, Sense Med, Pharmacy, Restaurant, Neo Estate modules.
- 2026-12-16 like.servic — Reel LikeServic Medica FR (demo), 22.5 s, music variant 3 (call timed out; history = succeeded).
- 2026-12-16 neolivis — Reel Neo Estate theme v0.2.6 + modules v0.5.0 EN, music variant 4 — media 17916951291568177.
- 2026-12-16 Story like.servic — Medica FR video — media 18141622654804877. Next story: neolivis.
- 2026-12-16 TikTok LikeServic (Buffer) — Medica FR video → type video, sent.
- 2026-12-16 LinkedIn (Buffer) — Medica FR video + FR text → type video, sent.
- 2026-12-16 @neolivis TikTok (manual) — Neo Estate EN video.
- Reach 15 Dec reels: like.servic Salon FA = 118 (best post so far), neolivis Gift FR = 6. Earlier reels: like.servic 26 / 16; neolivis 7 / 6.
- neolivis themes featured: Neo Mobile 14, Gift 15, Neo Estate 16. Next: Medic, Pharmacy, Restaurant, Sense Med, or a NeoLivis Gym feature (max 1 in 3).
- 2026-12-17 like.servic — Reel LikeServic Gift EN (demo, theme v2.0.3 + ext v2.1.0), 26.3 s, music variant 2 @126.3 BPM, cuts on the beat — media 18141387112732648.
- 2026-12-17 neolivis — Reel LikeServic Medic FR (demo, theme + ext v1.4.0), calm music variant 0 @63.2 BPM, beat-synced — media 18116015429621236.
- 2026-12-17 Story neolivis — Medic FR video — media 18116061779224511. Next story: like.servic.
- 2026-12-17 TikTok LikeServic (Buffer) — Gift EN video → type video, sent. (Thu: no LinkedIn.)
- 2026-12-17 @neolivis TikTok (manual) — Medic FR, with music + silent version (for a trending sound).
- 2026-12-17 Spam hidden: neolivis comment from ig.indiagrowthco ("send us this post on whatsapp").
- Reach 16 Dec reels: like.servic Medica FR 17, neolivis Neo Estate EN 4. 15 Dec Salon FA now 127.
- neolivis themes featured: Neo Mobile 14, Gift 15, Neo Estate 16, Medic 17. Next: Pharmacy, Restaurant, Sense Med or a NeoLivis Gym feature.
- 2026-12-18 (holiday look, rule I) like.servic — Reel Neo Mobile FA (demo, theme + Neo Mobile Core v1.0.0), xmas.py @126.3 BPM transpose +3 — media 17937251427421820.
- 2026-12-18 neolivis — Reel NeoLivis Gym EN "January is coming" (in development, v0.11), xmas.py @126.3 transpose -4 (call timed out; media list = published once) — media 18125260669984396.
- 2026-12-18 Story like.servic — Neo Mobile FA video — media 17970899003982081. Next story: neolivis.
- 2026-12-18 TikTok LikeServic (Buffer) — Neo Mobile FR Christmas video → type video, sent.
- 2026-12-18 LinkedIn (Buffer) — Neo Mobile FR video + FR Christmas text → type video, sent.
- 2026-12-18 @neolivis TikTok (manual) — NeoLivis Gym EN Christmas, music + silent.
- Reach 17 Dec reels: like.servic Gift EN 15, neolivis Medic FR 5. Neolivis gym posts so far: 18 Dec (next gym on neolivis not before 21 Dec).
