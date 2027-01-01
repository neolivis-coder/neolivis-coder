<p align="center"><a href="README.md">English</a> · <a href="README.fr.md">Français</a> · <b>فارسی</b></p>

<div dir="rtl">

# مرتضی دلاور — مهندس نرم‌افزار و توسعه‌دهندهٔ وب

مهندس فناوری اطلاعات و توسعه‌دهندهٔ وب در کانتون وو، سوئیس. **نرم‌افزار کسب‌وکار، موتور جستجو و پلتفرم وب** را از صفر تا پایان طراحی و می‌سازم: ایدهٔ محصول، مدل داده، امنیت، رابط چندزبانه، آزمایش، راه‌اندازی و پشتیبانی.

**NeoLivis** · محصولات و پروژه‌های وب — [neolivis.com](https://neolivis.com/) · **LikeServic** · خدمات فناوری و دیجیتال در اروپا — [likeservic.com](https://likeservic.com/) · **LikeNic** · میزبانی، دامنه و سرور — [likenic.com](https://likenic.com/)

> کد محصولات تجاری خصوصی است و هر نصب برای همان مشتری انجام می‌شود. بخش‌های عمومی (همین صفحه، معرفی تصویری محصولات، سایت زن·زندگی·آزادی) باز هستند.

## در یک نگاه

| | |
|---|---|
| **محصولات** | ۸ پروژهٔ فعال: نرم‌افزار مدیریت باشگاه (SaaS)، موتور جستجوی فارسی، پلتفرم املاک، سایت‌های فروشگاهی و درمانی، آرشیو حقوق بشر |
| **زبان‌ها** | فرانسوی، آلمانی، انگلیسی، ایتالیایی، فارسی (راست‌به‌چپ)، عربی، ترکی — هرکدام برای خوانندهٔ خودش نوشته شده |
| **فناوری** | PHP 8 / Laravel 12 / Filament 4 · Python 3.12 / FastAPI · PostgreSQL 16 (جداسازی در سطح ردیف) · WordPress / WooCommerce / Elementor · Playwright · Docker |
| **روش کار** | هر تغییر یک آزمایش خودکار یا بررسی در مرورگر دارد؛ بازبینی امنیتی پیش از هر نسخه؛ قانون حریم خصوصی سوئیس (nLPD) و اروپا (GDPR) |
| **تاریخچه** | نسخه‌ها و ادغام‌های هر پروژه، از اولین تغییر تا امروز: [history/](history/README.fa.md) |

## پروژه‌های اصلی

### NeoLivis Gym — نرم‌افزار مدیریت باشگاه (SaaS)
<a href="portfolio/gym-saas.fa.md"><img src="images/neogym-desktop.webp" width="420" alt="NeoLivis Gym"></a>

**Admin Club (اسکرین‌شات واقعی، داده دمو):**

<img src="portfolio/images/neogym-f-frontdesk.webp" width="420" alt="NeoLivis Gym — پذیرش Admin Club"> <img src="portfolio/images/neogym-f-member360.webp" width="420" alt="NeoLivis Gym — پرونده ۳۶۰ عضو">

**Member Portal (اسکرین‌شات واقعی، داده دمو):**

<img src="portfolio/images/neogym-f-memberapp.webp" width="300" alt="NeoLivis Gym — اپ Member Portal">

نرم‌افزار برای باشگاه‌ها و استودیوها: پذیرش با ورود QR، پروندهٔ کامل عضو، اشتراک و تعلیق، برنامهٔ کلاس‌ها، فاکتور با QR-bill سوئیس، دوره‌های حسابداری، گزارش‌ها، کارکنان و شیفت، کمد هوشمند، اپلیکیشن عضو (PWA)، **و از دسامبر ۲۰۲۶ دو CRM**: CRM باشگاه (تابلوی مشتریان بالقوه، کارهای پیگیری، گزارش قیف) و CRM فروش NeoLivis.
- Laravel 12، Filament 4، PostgreSQL با **جداسازی در سطح ردیف**: دادهٔ هر باشگاه در خودِ پایگاه داده جداست.
- ۹ نقش و حدود ۹۰ دسترسی که در سرور بررسی می‌شوند، محدودیت شعبه، ورود دومرحله‌ای برای نقش‌های حساس.
- ۵ زبان (FR، DE، IT، EN، FA). **۷۸۴ آزمایش خودکار**، بررسی در مرورگر همراه با آزمون دسترس‌پذیری.
- وضعیت: **نسخهٔ ۰٫۱۵ + CRM**، آمادهٔ آزمایش با یک باشگاه در سوئیس. [معرفی تصویری](portfolio/gym-saas.fa.md) · [تاریخچهٔ نسخه‌ها](history/README.fa.md#neolivis-gym)

### کاووش — موتور جستجوی فارسی
<img src="images/kaavoosh-home.svg" width="640" alt="Kaavoosh — Iranian theme home (real screenshot)">
<img src="images/kaavoosh-home-mobile.svg" width="300" alt="Kaavoosh — Iranian theme mobile (real screenshot)">

جستجوگر کسب‌وکارها، خدمات و محتوای ایرانی، ساخته‌شده برای اجرا روی سرور داخل ایران که در قطعی اینترنت بین‌الملل هم کار کند: **خزنده، ایندکس Tantivy (BM25) و رتبه‌بندیِ خودِ کاووش**، ماژول اختصاصی زبان فارسی، آگهی کسب‌وکار با مدیریت صاحب آن، ابزار صاحبان سایت، ورود پیامکی و پنل مدیریت.
- وضعیت: **v0.9.6 زنده روی kaavoosh.ir** (۲۷ دسامبر ۲۰۲۶ مستقر شد): تم ایرانی لاجوردی/فیروزه‌ای/طلایی، رابط رسپانسیو و ساده برای هر سطح سواد در ۱۳ زبان، ثبت کسب‌وکار بدون ورود در انتظار بررسی، جستجوی تصویر/ویدئو/خبر، پنل مدیریت با تأیید کسب‌وکار، تیکت و CRM. رتبه‌بندی قصد‌محور دسته‌های اشتباه را سخت حذف می‌کند (مثلاً برق‌کار برای تعمیر کامپیوتر)، شمارش و صفحه‌بندی سازگار است و خزنده حالا صفحه‌های دسته خدمات/رستوران را اول می‌گیرد و صف خزش دیده می‌شود. بررسی زنده ۲۷ دسامبر ۲۰۲۶: ۳٬۴۷۳ صفحه ایندکس‌شده، ۹٬۸۴۵ تصویر، ۱۴۶ ویدئو، ۳۸ خبر و ۰ کسب‌وکار؛ بدون کسب‌وکار و آمار جعلی و بعضی جستجوهای خدمات/رستوران تا رشد ایندکس صادقانه خالی‌اند. ارائه‌دهنده‌های ایمیل/پیامک/پیام‌رسان هنوز وصل نشده‌اند و صادقانه نشان داده می‌شوند. [تاریخچه نسخه‌ها](history/README.fa.md#kaavoosh)

![کاووش موبایل v0.8.0](images/kaavoosh-home-390-v080.svg)

*خانه موبایل کاووش (اسکرین‌شات v0.8.0؛ v0.9.6 زنده است).*

![کاووش تبلت v0.8.0](images/kaavoosh-home-768-v080.svg)

*خانه تبلت کاووش، v0.8.0 زنده.*
- Python 3.12، FastAPI + Jinja2 (رندر سمت سرور، راست‌به‌چپ، PWA)، PostgreSQL 16، Docker.
- خزندهٔ امن‌شده (محافظت در برابر SSRF و XML bomb، سقف برای هر دامنه). رابط به ۱۳ زبان.

### زن · زندگی · آزادی — خبر، یاد و آرشیو حقوق بشر
<a href="https://freedomwoman.neocities.org/fa/index.html"><img src="images/freedomwoman-banner.svg" width="420" alt="زن، زندگی، آزادی"></a>

سایتی غیرتجاری و چندزبانه (فارسی، عربی، انگلیسی، فرانسوی، آلمانی) برای یاد جان‌باختگان از سپتامبر ۲۰۲۲ و ثبت پرونده‌های حقوق بشر ایران — بررسی‌شده و با احترام به خانواده‌ها. طراحی، نگارش و گردآوری با **ربابه کمالی اردکانی**. مخزن عمومی: [freedomwoman-site](https://github.com/neolivis-coder/freedomwoman-site) · [دیدن سایت](https://freedomwoman.neocities.org/fa/index.html)

### Neo Estate — پلتفرم املاک
<a href="https://real.likenic.com/"><img src="images/estate-desktop.webp" width="420" alt="Neo Estate"></a>

اجاره، فروش، اقامت کوتاه و کارهای ساختمانی با پیش‌فاکتور؛ آگهی‌های تأییدشده، آژانس‌های چندشعبه، ثبت‌نام جدا برای هر نوع حساب، ۴ زبان، دو بازار آزمایشی (لوزان با فرانک، مونترال با دلار کانادا). [معرفی تصویری](portfolio/real-estate.fa.md) · [نسخهٔ نمایشی](https://real.likenic.com/)

## سایت‌ها و محصولات وردپرسی

هر محصول یک قالب (ظاهر) و یک افزونه (امکانات) است؛ قابل ویرایش در المنتور، چندزبانه و نصب‌شدنی مثل اپلیکیشن.

| محصول | کاربرد | وضعیت |
|---|---|---|
| [LikeServic Restaurant](portfolio/restaurant.fa.md) | سفارش سر میز با QR، بیرون‌بر، رزرو، فیش آشپزخانه، صفحهٔ انتظار | فعال در [رستوران کارون](https://restaurant-karun.ch/) |
| [LikeServic Gym Network](portfolio/gym-network.fa.md) | یک سایت برند و یک سایت برای هر باشگاه: اشتراک، کلاس، اعضا | فعال در [GoldGym](https://goldgym.ch/) |
| [Goldphone / Neo Mobile](portfolio/mobile-store.fa.md) | فروشگاه موبایل: لوازم جانبی بر اساس مدل، گوشی کارکردهٔ بررسی‌شده، تعمیر، خرید گوشی از مشتری؛ ۵ زبان | نمایشی ([mob.likenic.com](https://mob.likenic.com/))، اولین مشتری Goldphone لوزان |
| [LikeServic Market](portfolio/likeservic-market.fa.md) | فروشگاه مواد غذایی: ۵ زبان، موجودی و فاکتور Odoo، سفارش دوره‌ای؛ دو فروشگاه آماده، آریانا و Neo Bazar | نمایشی نسخهٔ ۱٫۴٫۰ |
| [LikeServic Gift](portfolio/gift-shop.fa.md) | سوغاتی سوئیس: ایدهٔ هدیه، جعبهٔ سفارشی، حساب عمده‌فروش، کاتالوگ چاپی؛ ۵ زبان همراه عربی | نمایشی نسخهٔ ۲٫۱ |
| [LikeServic Pharmacy](portfolio/pharmacy.fa.md) | جستجوی دارو با موجودی تأییدشده، ارسال نسخه، ارسال دارو | نمایشی |
| [LikeServic Medic](portfolio/medical-practice.fa.md) | نوبت‌دهی آنلاین، فهرست پزشکان، بخش بیمار، یادآوری | نمایشی |
| [LikeServic Medica](portfolio/aesthetic-clinic.fa.md) | کلینیک زیبایی: خدمات، برنامه‌ها، درخواست نوبت | نمایشی |
| [Sense Med](portfolio/surgery-practice.fa.md) | مطب جراحی: تخصص‌ها، مسیر بیمار، نوبت | نمایشی |
| [LikeServic Salon](portfolio/barbershop.fa.md) | آرایشگاه: رزرو، صف زنده، فهرست انتظار | در حال ساخت |
| [NEO Market](https://shop.likenic.com/) | فروشگاه آنلاین مواد غذایی ایرانی، سفارش عمده برای رستوران‌ها، بار ایران ← سوئیس | در جریان |
| [NeoLivis](https://neolivis.com/) | سایت خودمان: ۶ زبان، نمایش زندهٔ طراحی، کاتالوگ، فهرست متخصصان، آگهی شغلی، چت داخلی | فعال (سایت توسعه) |


## کاتالوگ کامل وردپرسی — تک‌تک قالب‌ها و افزونه‌ها

هر محصول زیر قالب یا افزونه واقعی‌ای است که نوشته‌ام. عکس‌ها اسکرین‌شات واقعی سایت زنده یا دمو هستند (داده دمو ساختگی، بدون داده شخصی). کد خصوصی می‌ماند و راه‌اندازی برای هر مشتری انجام می‌شود.

### LikeServic Restaurant

<img src="portfolio/images/karun-desktop.webp" width="420" alt="LikeServic Restaurant — real screenshot">

رستوران‌ها: سفارش با QR سر میز، بیرون‌بر، رزرو و فیش آشپزخانه. **وضعیت:** زنده — رستوران کارون

| قالب / افزونه | نسخه |
|---|---|
| Theme likeservic + child | 3.0.3 |
| Plugin likeservic-restaurant | 1.3.3 |

### LikeServic Gym Network

<img src="portfolio/images/goldgym-desktop.webp" width="420" alt="LikeServic Gym Network — real screenshot">

زنجیره باشگاه‌ها: سایت برند و سایت جدا برای هر باشگاه، اشتراک و کلاس. **وضعیت:** زنده — GoldGym

| قالب / افزونه | نسخه |
|---|---|
| Tailored network installation (WooCommerce) | — |

### Goldphone / Neo Mobile

<img src="portfolio/images/mob-desktop.webp" width="420" alt="Goldphone / Neo Mobile — real screenshot">

مغازه موبایل: لوازم بر اساس مدل، گوشی کارکرده بررسی‌شده، تعمیر و معاوضه؛ ۵ زبان. **وضعیت:** دمو؛ مشتری اول Goldphone

| قالب / افزونه | نسخه |
|---|---|
| Theme goldphone + goldphone-child | 1.0.0 |
| Plugin gp-core / Neo Mobile Core | 1.0.0 |
| Mobile Retail theme + core (staging line) | — |

### LikeServic Market

<img src="portfolio/images/market-desktop.webp" width="420" alt="LikeServic Market — Neo Bazar"> <img src="portfolio/images/market-ariana-home.webp" width="420" alt="LikeServic Market — Ariana">

فروشگاه‌های مواد غذایی: یک محصول، دو فروشگاه آماده، موجودی و فاکتور Odoo؛ ۵ زبان. **وضعیت:** دمو نسخه ۱٫۴٫۰

| قالب / افزونه | نسخه |
|---|---|
| Theme likeservic-market + ariana / neobazar | 1.4.0 |
| Plugin likeservic-market | 1.4.0 |
| Plugin likeservic-orders | 1.0.0 |

### LikeServic Gift

<img src="portfolio/images/gift-desktop.webp" width="420" alt="LikeServic Gift — real screenshot">

فروشگاه سوغاتی سوئیسی: کاتالوگ، پیداکننده هدیه، جعبه دلخواه و بخش تجاری؛ ۵ زبان. **وضعیت:** دمو نسخه ۲٫۱

| قالب / افزونه | نسخه |
|---|---|
| Theme likeservic-gift-child | 2.0.3 |
| Plugin likeservic-gift | 2.1.0 |

### LikeServic Pharmacy

<img src="portfolio/images/pharm-desktop.webp" width="420" alt="LikeServic Pharmacy — real screenshot">

داروخانه‌ها: موجودی تأییدشده، ارسال نسخه، تحویل و حساب حرفه‌ای. **وضعیت:** دمو

| قالب / افزونه | نسخه |
|---|---|
| Theme likeservic-pharmacy-child | 1.0.0 |
| Plugin likeservic-pharmacy | 1.5.0 |

### LikeServic Medic

<img src="portfolio/images/clinic-desktop.webp" width="420" alt="LikeServic Medic — real screenshot">

مطب و کلینیک: نوبت آنلاین، فهرست پزشکان، پنل بیمار و یادآور. **وضعیت:** دمو

| قالب / افزونه | نسخه |
|---|---|
| Theme likeservic-medica + child | 1.4.0 |
| Plugin likeservic-medic | 1.4.0 |

### LikeServic Medica

<img src="portfolio/images/beauty-desktop.webp" width="420" alt="LikeServic Medica — real screenshot">

کلینیک زیبایی: پیداکننده درمان، برنامه‌ها و درخواست نوبت. **وضعیت:** دمو

| قالب / افزونه | نسخه |
|---|---|
| Theme ls-clinique | 1.7.1 |
| Plugin likeservic-medica | 1.7.1 |

### Sense Med

<img src="portfolio/images/med-desktop.webp" width="420" alt="Sense Med — real screenshot">

مطب جراحی: تخصص‌ها، مسیر بیمار و نوبت. **وضعیت:** دمو

| قالب / افزونه | نسخه |
|---|---|
| Theme sense-med + child | 1.0.0 |
| Plugin sense-core | 1.0.4 |

### LikeServic Salon

<img src="portfolio/images/salon-desktop.webp" width="420" alt="LikeServic Salon — real screenshot">

آرایشگاه و سلمانی: رزرو، صف زنده، لیست انتظار و تقویم. **وضعیت:** در حال تکمیل (۰٫۱۱٫۱)

| قالب / افزونه | نسخه |
|---|---|
| Theme ls-salon + child | 0.11.1 |
| Plugin likeservic-salon | 0.11.1 |

### NEO Market / NEO Store

<img src="images/store-desktop.webp" width="420" alt="NEO Market / NEO Store — real screenshot">

خواربار فارسی، سفارش تجاری و بار ایران به سوئیس. **وضعیت:** در حال انجام

| قالب / افزونه | نسخه |
|---|---|
| Theme neo-store + child | — |
| Plugins neo-core, neo-cargo, neo-chat, neo-elementor, neo-odoo | — |

### Neo Estate

<img src="portfolio/images/estate-desktop.webp" width="420" alt="Neo Estate — real screenshot">

املاک: آگهی بررسی‌شده، اجاره، فروش، اقامت کوتاه و کارهای ساختمانی با پیش‌فاکتور. **وضعیت:** دمو / پایلوت لوزان و مونترال

| قالب / افزونه | نسخه |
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

سایت استودیو: کاتالوگ، سازنده دمو، متخصصان، شغل، چت و لایسنس؛ ۶ زبان. **وضعیت:** سایت توسعه زنده

| قالب / افزونه | نسخه |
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

سایت برند خدمات آی‌تی و دیجیتال در اروپا. **وضعیت:** زنده

| قالب / افزونه | نسخه |
|---|---|
| Theme likeservic-theme | 1.4.2 |

## نمونه‌کارها

<a href="https://real.likenic.com/"><img src="images/estate-desktop.webp" width="250" alt="Neo Estate (نمایشی)"></a>
<a href="https://restaurant-karun.ch/"><img src="images/karun-desktop.webp" width="250" alt="رستوران کارون"></a>
<a href="https://goldgym.ch/"><img src="images/goldgym-desktop.webp" width="250" alt="GoldGym"></a>
<a href="https://mob.likenic.com/"><img src="images/mob-desktop.webp" width="250" alt="Neo Mobile (نمایشی)"></a>
<a href="https://gif.likenic.com/"><img src="images/gift-desktop.webp" width="250" alt="LikeServic Gift (نمایشی)"></a>
<a href="https://pharm.likenic.com/"><img src="images/pharm-desktop.webp" width="250" alt="داروخانه (نمایشی)"></a>
<a href="https://clinic.likenic.com/"><img src="images/clinic-desktop.webp" width="250" alt="مطب پزشکی (نمایشی)"></a>
<a href="https://beuti.likenic.com/"><img src="images/beauty-desktop.webp" width="250" alt="کلینیک زیبایی (نمایشی)"></a>
<a href="https://med.likenic.com/"><img src="images/med-desktop.webp" width="250" alt="مطب جراحی (نمایشی)"></a>
<a href="https://shop.likenic.com/"><img src="images/store-desktop.webp" width="250" alt="NEO Market (نمایشی)"></a>
<a href="https://neolivis.com/"><img src="images/neolivis-desktop.webp" width="250" alt="NeoLivis"></a>
<a href="https://likeservic.com/"><img src="images/likeservic-desktop.webp" width="250" alt="LikeServic"></a>

رستوران کارون و GoldGym سایت‌های واقعی مشتری هستند. بقیه نسخه‌های نمایشی با نام، نشانی و افراد ساختگی‌اند.

## روش کار من

- **امنیت از ابتدا:** دسترسی‌ها در سرور بررسی می‌شوند، دادهٔ مشتریان در پایگاه داده جداست، ورود دومرحله‌ای برای مدیران، بازبینی امنیتی پیش از هر نسخه، هیچ رمزی در کد نیست.
- **آزموده:** برای هر اصلاح یک آزمایش خودکار، بررسی در مرورگر روی کامپیوتر و موبایل، آزمون دسترس‌پذیری (WCAG A/AA).
- **واقعاً چندزبانه:** راست‌به‌چپ (فارسی، عربی) در همه‌جا؛ هر زبان برای خوانندهٔ خودش نوشته می‌شود.
- **حریم خصوصی:** nLPD سوئیس و GDPR اروپا — دادهٔ کمینه، مدت نگهداری، رضایت ثبت‌شده برای هر کانال.
- **میزبانی:** سرورهای اروپایی از طریق LikeNic. کار از راه دور ممکن است. تماس: **neolivis@gmail.com** · [likeservic.com](https://likeservic.com/)

</div>
