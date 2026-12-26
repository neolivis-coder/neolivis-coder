<p align="center"><a href="README.md">English</a> · <a href="README.fr.md">Français</a> · <b>فارسی</b></p>

<div dir="rtl">

# مرتضی دلاور — مهندس نرم‌افزار و توسعه‌دهندهٔ وب

مهندس فناوری اطلاعات و توسعه‌دهندهٔ وب در کانتون وو، سوئیس. **نرم‌افزار کسب‌وکار، موتور جستجو و پلتفرم وب** را از صفر تا پایان طراحی و می‌سازم: ایدهٔ محصول، مدل داده، امنیت، رابط چندزبانه، آزمایش، راه‌اندازی و پشتیبانی.

**NeoLivis** · محصولات و پروژه‌های وب — [neo.likenic.com](https://neo.likenic.com/) · **LikeServic** · خدمات فناوری و دیجیتال در اروپا — [likeservic.com](https://likeservic.com/) · **LikeNic** · میزبانی، دامنه و سرور — [likenic.com](https://likenic.com/)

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

نرم‌افزار برای باشگاه‌ها و استودیوها: پذیرش با ورود QR، پروندهٔ کامل عضو، اشتراک و تعلیق، برنامهٔ کلاس‌ها، فاکتور با QR-bill سوئیس، دوره‌های حسابداری، گزارش‌ها، کارکنان و شیفت، کمد هوشمند، اپلیکیشن عضو (PWA)، **و از دسامبر ۲۰۲۶ دو CRM**: CRM باشگاه (تابلوی مشتریان بالقوه، کارهای پیگیری، گزارش قیف) و CRM فروش NeoLivis.
- Laravel 12، Filament 4، PostgreSQL با **جداسازی در سطح ردیف**: دادهٔ هر باشگاه در خودِ پایگاه داده جداست.
- ۹ نقش و حدود ۹۰ دسترسی که در سرور بررسی می‌شوند، محدودیت شعبه، ورود دومرحله‌ای برای نقش‌های حساس.
- ۵ زبان (FR، DE، IT، EN، FA). **۷۸۴ آزمایش خودکار**، بررسی در مرورگر همراه با آزمون دسترس‌پذیری.
- وضعیت: **نسخهٔ ۰٫۱۵ + CRM**، آمادهٔ آزمایش با یک باشگاه در سوئیس. [معرفی تصویری](portfolio/gym-saas.fa.md) · [تاریخچهٔ نسخه‌ها](history/README.fa.md#neolivis-gym)

### کاووش — موتور جستجوی فارسی
<img src="images/kaavoosh-banner.svg" width="420" alt="کاووش — موتور جستجوی فارسی">

جستجوگر کسب‌وکارها، خدمات و محتوای ایرانی، ساخته‌شده برای اجرا روی سرور داخل ایران که در قطعی اینترنت بین‌الملل هم کار کند: **خزنده، ایندکس Tantivy (BM25) و رتبه‌بندیِ خودِ کاووش**، ماژول اختصاصی زبان فارسی، آگهی کسب‌وکار با مدیریت صاحب آن، ابزار صاحبان سایت، ورود پیامکی و پنل مدیریت.
- وضعیت: **v0.5.0** زنده روی kaavoosh.ir (۲۶ دسامبر ۲۰۲۶ ادغام و مستقر شد): رسپانسیو، ثبت‌نام ایمیل و شماره، آرشیو دسته‌ها، جستجوی تصویر و ویدیو، پنل مدیریت با تأیید کسب‌وکار، تیکت و CRM؛ خزنده فعال و ایندکس از صفر در حال رشد، بدون کسب‌وکار و آمار جعلی. زیباسازی v0.6.0 ادغام شده و استقرار روی سایت زنده قدم جداگانه‌ای است. [تاریخچه نسخه‌ها](history/README.fa.md#kaavoosh)
- Python 3.12، FastAPI + Jinja2 (رندر سمت سرور، راست‌به‌چپ، PWA)، PostgreSQL 16، Docker.
- خزندهٔ امن‌شده (محافظت در برابر SSRF و XML bomb، سقف برای هر دامنه). رابط به ۱۳ زبان.
- وضعیت: **نسخهٔ ۰٫۴** روی kaavoosh.ir فعال است و ایندکس در حال رشد. [تاریخچهٔ نسخه‌ها](history/README.fa.md#kaavoosh)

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
| [LikeServic Gift](portfolio/gift-shop.fa.md) | سوغاتی سوئیس: ایدهٔ هدیه، جعبهٔ سفارشی، حساب عمده‌فروش، کاتالوگ چاپی؛ ۵ زبان همراه عربی | نمایشی نسخهٔ ۲٫۱ |
| [LikeServic Pharmacy](portfolio/pharmacy.fa.md) | جستجوی دارو با موجودی تأییدشده، ارسال نسخه، ارسال دارو | نمایشی |
| [LikeServic Medic](portfolio/medical-practice.fa.md) | نوبت‌دهی آنلاین، فهرست پزشکان، بخش بیمار، یادآوری | نمایشی |
| [LikeServic Medica](portfolio/aesthetic-clinic.fa.md) | کلینیک زیبایی: خدمات، برنامه‌ها، درخواست نوبت | نمایشی |
| [Sense Med](portfolio/surgery-practice.fa.md) | مطب جراحی: تخصص‌ها، مسیر بیمار، نوبت | نمایشی |
| [LikeServic Salon](portfolio/barbershop.fa.md) | آرایشگاه: رزرو، صف زنده، فهرست انتظار | در حال ساخت |
| [NEO Market](https://shop.likenic.com/) | فروشگاه آنلاین مواد غذایی ایرانی، سفارش عمده برای رستوران‌ها، بار ایران ← سوئیس | در جریان |
| [NeoLivis](https://neo.likenic.com/) | سایت خودمان: ۶ زبان، نمایش زندهٔ طراحی، کاتالوگ، فهرست متخصصان، آگهی شغلی، چت داخلی | فعال (سایت توسعه) |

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
<a href="https://neo.likenic.com/"><img src="images/neolivis-desktop.webp" width="250" alt="NeoLivis"></a>
<a href="https://likeservic.com/"><img src="images/likeservic-desktop.webp" width="250" alt="LikeServic"></a>

رستوران کارون و GoldGym سایت‌های واقعی مشتری هستند. بقیه نسخه‌های نمایشی با نام، نشانی و افراد ساختگی‌اند.

## روش کار من

- **امنیت از ابتدا:** دسترسی‌ها در سرور بررسی می‌شوند، دادهٔ مشتریان در پایگاه داده جداست، ورود دومرحله‌ای برای مدیران، بازبینی امنیتی پیش از هر نسخه، هیچ رمزی در کد نیست.
- **آزموده:** برای هر اصلاح یک آزمایش خودکار، بررسی در مرورگر روی کامپیوتر و موبایل، آزمون دسترس‌پذیری (WCAG A/AA).
- **واقعاً چندزبانه:** راست‌به‌چپ (فارسی، عربی) در همه‌جا؛ هر زبان برای خوانندهٔ خودش نوشته می‌شود.
- **حریم خصوصی:** nLPD سوئیس و GDPR اروپا — دادهٔ کمینه، مدت نگهداری، رضایت ثبت‌شده برای هر کانال.
- **میزبانی:** سرورهای اروپایی از طریق LikeNic. کار از راه دور ممکن است. تماس: **neolivis@gmail.com** · [likeservic.com](https://likeservic.com/)

</div>
