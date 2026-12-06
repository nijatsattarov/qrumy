# Qrumy.com — SEO audit and implementation report (December 2026)

Scope: the public site (home, 10 free tool pages, pricing, blog, contact, legal), the new
product landing pages and the new languages. Nothing here touches the app (`/app/`),
authentication, Google sign-in, payments or subscriptions. No production server, `.env`,
Docker Compose file or database credential was changed. No Search Console token or
verification code was created. The changes were checked in the local dev environment and
with the test suite. They have **not** been deployed.

---

## 1. Audit findings

Priority: **Critical** = blocks indexing or misleads users · **High** = large ranking or
conversion loss · **Medium** = clear improvement · **Low** = polish.

| # | Priority | Finding | File / URL | Why it matters | Solution | Status |
|---|---|---|---|---|---|---|
| 1 | Critical | Product pages did not exist. Every product linked only to `/#products`, so there was no indexable page for "digital menu QR", "digital business card", "QR survey" and similar searches. | `apps/marketing/views.py`, `/#products` | Search engines rank pages, not anchors. A product without a URL cannot rank. | 7 product landing pages in 5 languages, with H1, benefits, steps, uses, FAQ, a real screenshot, internal links, CTA and JSON-LD. | Done |
| 2 | High | The site was available only in EN and AZ. | `config/settings/base.py` | The main markets need Russian, Turkish and German search results. | Added `ru`, `tr`, `de` (`/ru/`, `/tr/`, `/de/`) with translated public pages, tool pages and product pages, reciprocal hreflang and x-default. | Done |
| 3 | High | Fallback pages were indexable duplicates. Legal and contact pages without a translation showed the English text under `/az/…` URLs, and the same would have happened under `/ru/…`, `/tr/…` and `/de/…`. | `views.legal`, `contact.contact` | Indexable duplicate content in the wrong language. hreflang pointed to pages that are not in that language. | A page shown in another language is now `noindex, follow`, has no hreflang, and is left out of the sitemap. hreflang and the sitemap list only the languages that really have the document. | Done |
| 4 | High | The blog index of a language with no posts was indexable. | `/ru/blog/` etc. | An empty page ("No posts yet") with no value. | `noindex` when a language has no published post. The sitemap lists the blog only in languages that have posts. | Done |
| 5 | High | Blog posts in different languages were not linked. Each post declared hreflang only for itself. | `blog_post.html` | Google could not tell that `/blog/static-vs-dynamic/` and `/az/blog/statik-ve-dinamik-qr-kod/` are the same article. | New field `Post.translation_group` (additive migration). Published versions in the same group get reciprocal hreflang and x-default. Switching language on a post now leads to that language's version. | Done |
| 6 | High | Only 2 blog articles per language. | `/blog/` | Little topical authority and few entry pages for informational searches. | 6 new articles × 5 languages, plus RU/TR/DE versions of the 2 existing ones: 36 new **drafts**, each with a cover image and internal links to tools and products. | Done. Drafts wait for editorial review. |
| 7 | High | No "Digital Menu" card on the home page, although the module is live and named in the FAQ. | `views.PRODUCTS` | Inconsistent product list, and a live product without an entry point. | Card added, plus "Learn more about …" links from every live product to its landing page. | Done |
| 8 | Medium | The header menu wrapped onto two lines in Russian, German and Azerbaijani at 1024–1440 px. | `templates/layouts/marketing.html` | Broken look; CLS risk on the menu. | `whitespace-nowrap`. "How it works" shows from 2xl and "FAQ" from xl (both are home-page anchors and also in the footer). Below 1024 px the mobile menu is used. Checked at 1024, 1280 and 1440 px in all 5 languages. | Done |
| 9 | Medium | The footer had no links to products. | footer | Weak internal linking to commercial pages. | The footer "Product" column lists the live product pages. | Done |
| 10 | Medium | Inter had no Cyrillic subset. | `assets/app.css` | Russian text would fall back to a system font, causing a layout shift and a font mismatch. | Self-hosted `inter-cyrillic` and `inter-cyrillic-ext` woff2 files with `unicode-range`, so they load only on pages that need them. | Done |
| 11 | Medium | Blog markup did not support numbered lists. | `templatetags/legal.py` | Step-by-step guides (HowTo-style content) rendered as plain lines. | `1. ` lines now render as `<ol>`. The text is still escaped first. | Done |
| 12 | Medium | Product CTA clicks were not counted. | `product.html`, `static/js/app.js` | No funnel data for the new pages. | The product page is a tracking root (`data-track-page="product:<slug>"`) and uses the existing first-party counters. No new script and no duplicate events. | Done |
| 13 | Medium | Promo "Qara cümə: ilk 3 ay 30% endirim" (coupon QARA30) exists in the dev database: inactive, with no end date. | admin → Promo | If someone switches it on during the free beta, it advertises a discount on plans that cannot be bought yet. | Not changed (it is data). **Check production**: keep it inactive, or give it an end date and use it only when paid plans exist. | Manual |
| 14 | Low | og:locale covered only en/az. | `layouts/marketing.html` | Social previews in the wrong locale. | og:locale and og:locale:alternate for all 5 languages. | Done |
| 15 | Low | The dashboard is not translated into ru/tr/de. | `locale/*` | Users who pick RU/TR/DE see the dashboard in English. | Stated openly in the FAQ ("the dashboard is fully translated into English and Azerbaijani"). Translate the app strings later. | Open |

Checked and found correct (no change needed): one canonical per page on `SITE_URL` without a
query string; robots.txt blocks `/app/`, `/accounts/` and internal endpoints but not CSS or
JS, and does not reveal the admin path; private pages send `X-Robots-Tag: noindex`;
http→https and www→apex in one hop (Nginx); 404 page with status 404 and noindex; no GA4
(so no duplicate GA4 events); FAQPage only where the FAQ is visible.

---

## 2. Modified and new files

**New**
- `apps/marketing/seo_products.py`: the 7 product pages (EN + AZ content, related products, tools, screenshots).
- `apps/marketing/content/` (`__init__.py`, `tools_{ru,tr,de}.py`, `products_{ru,tr,de}.py`): RU/TR/DE content for the tool and product pages.
- `apps/marketing/templates/marketing/product.html`
- `static/marketing/screens/*.webp`: 14 real screenshots with demo data (EN + AZ), 25–41 KB each.
- Cyrillic Inter fonts: copied to `static/vendor/fonts/` by `scripts/vendor.mjs` during `npm run build` (generated at build time, not committed).
- `locale/{ru,tr,de}/LC_MESSAGES/django.po`: 583 public strings each.
- `apps/marketing/blog_seed/drafts/*.txt`: 36 draft articles.
- Migrations (see section 11): `marketing/0011_more_languages`, `0012_post_translation_group`, `0013_seed_draft_posts`, and `0006`/`0002`/`0003`/`0002`/`0002` `_more_languages` in accounts, events, menus, organizations and surveys.
- `apps/marketing/tests/test_languages_products.py`
- `docs/SEO_AUDIT.md` (this file).

**Changed**
- `config/settings/base.py`: LANGUAGES, native names, og locales.
- `config/urls.py`: product sitemap.
- `apps/marketing/`: `urls.py`, `views.py`, `contact.py`, `seo.py`, `seo_tools.py`, `sitemaps.py`, `models.py`, `admin.py`, `templatetags/seo_tags.py`, `templatetags/legal.py`, `templates/marketing/home.html`, `templates/marketing/blog_post.html`.
- `apps/core/templatetags/qrumy.py`: `lang_name` and `og_locales`.
- `templates/layouts/marketing.html`, `templates/components/language_switcher.html`, `templates/components/user_menu.html`.
- `assets/app.css`, `scripts/vendor.mjs`
- `locale/az/LC_MESSAGES/django.po`
- Tests: `apps/marketing/tests/test_seo.py` and `test_blog.py` (updated for 5 languages and translation links).
- `docs/SEO.md`, `docs/DEPLOYMENT.md`

---

## 3. Keyword map (one primary intent per URL, so pages do not compete)

| URL | EN primary | AZ primary | RU primary | TR primary | DE primary |
|---|---|---|---|---|---|
| `/` | free qr code generator | pulsuz qr kod yaratmaq | бесплатный генератор qr кодов | ücretsiz qr kod oluşturucu | qr code generator kostenlos |
| `/qr-code-generator/` | qr code generator (tool) | qr kod generatoru | генератор qr кодов | qr kod oluşturma | qr code erstellen |
| `/wifi-qr-code-generator/` | wifi qr code | wifi qr kod | qr код wifi | wifi qr kod | wlan qr code |
| `/vcard-qr-code-generator/` | vcard qr code | vizit kart qr kod (vCard) | qr код визитки vcard | vcard qr kod | vcard qr code |
| other 7 tools | url / email / phone / whatsapp / sms / location / text qr code | same, AZ | same, RU | same, TR | same, DE |
| `/dynamic-qr-code-generator/` | dynamic qr code generator | dinamik qr kod | динамический qr код | dinamik qr kod | dynamischer qr code |
| `/digital-business-card/` | digital business card | rəqəmsal vizit kart | электронная визитка | dijital kartvizit | digitale visitenkarte |
| `/digital-menu/` | qr code menu / digital menu | qr menyu / rəqəmsal menyu | qr меню | qr menü | qr code speisekarte |
| `/qr-code-survey/` | qr code survey / customer feedback | qr sorğu / müştəri rəyi | qr опрос / отзывы клиентов | qr anket | qr code umfrage |
| `/event-lead-capture/` | trade show lead capture | sərgidə müştəri toplama | сбор лидов на выставке | fuar müşteri adayı toplama | messe leads erfassen |
| `/event-qr-code/` | event qr code / rsvp qr code | tədbir qr kodu | qr-код для мероприятия | etkinlik qr kodu | event qr code |
| `/qr-code-asset-management/` | qr code asset management | avadanlıq uçotu qr | учёт оборудования qr | qr varlık yönetimi | qr code inventarverwaltung |
| `/multi-link-page/` | link in bio / multi-link qr | multi-link səhifə | мультиссылка | çoklu bağlantı sayfası | link in bio seite |
| `/pricing/` | qr code generator pricing | qiymətlər | цены | fiyatlar | preise |
| Blog | informational ("how to…", "what is…") | same | same | same | same |

Cannibalization rules applied:
- The **vCard tool** targets "vcard qr code" (static and free). The **digital card** targets "digital business card".
- **Event QR code** (`/event-qr-code/`) targets guests: RSVP, add to calendar, tickets and check-in. **Event lead capture** (`/event-lead-capture/`) targets exhibitors collecting leads at a stand. The two pages link to each other.
- The **QR code generator** tool targets the generic term. **Dynamic** has its own page.
- Blog posts target questions ("how to…", "size", "static vs dynamic") and link to the commercial page instead of competing with it.

---

## 4. Page metadata (product pages, EN/AZ; RU/TR/DE are in `apps/marketing/content/`)

| URL | Title | H1 | Description length |
|---|---|---|---|
| /dynamic-qr-code-generator/ | Dynamic QR Code Generator – Edit & Track Scans \| Qrumy | Dynamic QR Code Generator | 162 |
| /az/dynamic-qr-code-generator/ | Dinamik QR Kod Generatoru – Redaktə və Skan Statistikası \| Qrumy | Dinamik QR Kod Generatoru | 149 |
| /digital-business-card/ | Digital Business Card with QR Code – Qrumy Card | Digital Business Card with QR Code | 159 |
| /az/digital-business-card/ | QR Kodlu Rəqəmsal Vizit Kartı – Qrumy Card | QR Kodlu Rəqəmsal Vizit Kartı | 159 |
| /digital-menu/ | Digital Menu QR Code for Restaurants & Cafés \| Qrumy | Digital Menu with QR Code for Restaurants | 156 |
| /az/digital-menu/ | Restoran və Kafelər üçün QR Kodlu Rəqəmsal Menyu \| Qrumy | Restoranlar üçün QR Kodlu Rəqəmsal Menyu | 144 |
| /qr-code-survey/ | QR Code Survey & Customer Feedback Tool \| Qrumy | QR Code Surveys for Customer Feedback | 161 |
| /az/qr-code-survey/ | QR Kod ilə Sorğu və Müştəri Rəyi \| Qrumy | Müştəri Rəyi üçün QR Kodlu Sorğular | 154 |
| /event-lead-capture/ | Event & Trade Show Lead Capture with QR Codes \| Qrumy | Trade Show and Event Lead Capture | 156 |
| /az/event-lead-capture/ | Sərgi və Tədbirlərdə QR Kodla Müştəri Toplama \| Qrumy | Sərgi və Tədbirlərdə Müştəri Toplama | 150 |
| /qr-code-asset-management/ | QR Code Asset Management & Maintenance Tracking \| Qrumy | QR Code Asset Management and Fault Reporting | 160 |
| /az/qr-code-asset-management/ | QR Kodla Avadanlıq Uçotu və Texniki Xidmət \| Qrumy | QR Kodla Avadanlıq Uçotu və Nasazlıq Bildirişi | 152 |
| /multi-link-page/ | Multi-Link Page with QR Code – Link in Bio \| Qrumy | Multi-Link Page with QR Code | 153 |
| /az/multi-link-page/ | QR Kodlu Multi-Link Səhifəsi – Bütün Linklər Bir Yerdə \| Qrumy | QR Kodlu Multi-Link Səhifəsi | 152 |

Each of these can be overridden per language in admin → **Səhifə SEO-su**. The page keys are `product:<slug>`.

Structured data on product pages:
- Organization, SoftwareApplication (with the screenshot, `offers.price` 0, "Free during the beta"), BreadcrumbList, and FAQPage (the FAQ is visible on the page).
- No ratings or reviews.

---

## 5. Landing pages

**Created** (each in EN, AZ, RU, TR, DE; 35 URLs):
- `/dynamic-qr-code-generator/`
- `/digital-business-card/`
- `/digital-menu/`
- `/qr-code-survey/`
- `/event-lead-capture/`
- `/qr-code-asset-management/`
- `/multi-link-page/`

**Reused instead of duplicated:**
- Free QR code, URL, Wi-Fi, vCard, email, phone, WhatsApp, SMS, location and text generators: the existing 10 tool pages, now in 5 languages.
- Pricing: the existing `/pricing/` page.

**Not created, because the product is not released:**
- Qrumy Intelligence (AI) and Agency are shown as "Coming soon" on the home page.
- A product page returns 404 while its module is not in `QRUMY_AVAILABLE_MODULES`, and it is not in the sitemap.

**Not created, to avoid thin or duplicate pages:**
- Separate "QR code for restaurants / hotels / retail" pages. The use cases are covered on the product pages and in the blog.
- Add them only with unique content.

---

## 6. Blog roadmap (20 topics)

The **8 articles marked ✅ are written** and seeded as drafts in all 5 languages. The others are suggestions to write and review by hand.

1. ✅ Static vs dynamic QR codes (EN/AZ published, RU/TR/DE draft)
2. ✅ How to collect customer feedback with a QR code (EN/AZ published, RU/TR/DE draft)
3. ✅ How to create a QR code menu for your restaurant
4. ✅ Digital business cards: how they work
5. ✅ How to share your Wi-Fi with a QR code
6. ✅ QR code size and printing guide
7. ✅ Capture and follow up event leads with QR codes
8. ✅ Equipment QR labels: maintenance and fault reporting
9. How to track QR code scans (what the analytics show)
10. Can QR codes expire? (static vs dynamic, paused codes)
11. Are QR codes safe? Spotting fake codes (quishing)
12. QR codes on product packaging: ideas and rules
13. NPS, CSAT and CES explained, with a QR survey example
14. QR codes for hotels: Wi-Fi, menu, feedback, room info
15. Link-in-bio pages for small businesses
16. QR codes for Google reviews (and when to use a survey first)
17. QR code design: colours, logo and frames that still scan
18. Asset tagging: QR vs barcode vs NFC
19. Trade-show checklist: before, during and after the event
20. QR codes in Azerbaijan, Türkiye and the DACH region: local use cases

**Publishing:**
- Admin → **Blog yazıları** → filter by status "Draft" → read and correct each draft → select it → **Publish now**.
- Versions in the same translation group link to each other automatically, but only once each one is published.

---

## 7. Core Web Vitals and performance

- **LCP:** the product screenshot is the LCP element. It is preloaded (`<link rel="preload" as="image" fetchpriority="high">`), has explicit `width`/`height`, and is WebP (25–41 KB).
- **CLS:** every image has dimensions. Fonts are self-hosted with `font-display: swap`. The Cyrillic subset loads only through `unicode-range`. The header no longer wraps.
- **No new third-party scripts, and no new npm or Python dependencies.**
- Tailwind CSS is built at deploy (`npm run build:css`). The product page adds only a few utility classes.
- **Recommended after deploy:**
  - Run PageSpeed Insights on `/`, `/digital-menu/` and `/ru/`.
  - Check the CrUX field data in Search Console after 28 days.

---

## 8. Analytics

- There is no GA4 on the site, and none was added (that would need a consent banner and a CSP change). This means there are no duplicate GA4 events.
- The first-party anonymous counters (`SiteEvent`) now also count CTA clicks on product pages, with page key `product:<slug>`. See admin → home → Acquisition funnel.
- **Search Console:**
  - Not accessed, and no token was created.
  - Follow `docs/SEO.md` → *Google Search Console*.
  - Submit `https://qrumy.com/sitemap.xml`. It now includes product pages and RU/TR/DE URLs.

---

## 9. Competitor analysis (positioning only; no text or assets were copied)

| Competitor | Strength | Gap Qrumy can use |
|---|---|---|
| QR Code Monkey | Free static generator with strong design options; huge backlink profile | No product suite and no team features. Qrumy: free generator **plus** surveys, menus, cards, assets and events in one account. |
| QR TIGER | Many QR types, enterprise features, strong blog | Complex pricing, upsell-heavy. Qrumy: simple, free during the beta, AZ/TR/RU/DE local language. |
| ME-QR | Many languages, many type pages | Ad-heavy free tier. Qrumy: clean, no ads, honest "free beta". |
| Uniqode (Beaconstac) | Enterprise, compliance, digital cards | Expensive and English-first. Qrumy: SMB-friendly, regional languages. |
| Flowcode | Brand, design, US marketing | US-focused, few languages. |
| QR.io | Simple dynamic QR | "Free trial" that turns into a paid subscription is a common complaint category. Qrumy: no credit card, and the free generator needs no sign-up. |
| MyQRCode | Simple dynamic QR, menus | Similar trial complaints; few B2B modules (assets, leads). |

Content gaps worth owning:
- Azerbaijani-language QR content, which has almost no competition.
- QR asset management and event lead capture (few dedicated pages from QR generator brands).
- Honest comparisons of "free vs trial".

---

## 10. Remaining manual tasks

1. **Review and publish the 36 blog drafts** (admin → Blog yazıları). Before publishing, a native speaker should read RU, TR and DE.
2. **Promo:** in production, check that "Qara cümə" (or any promo) is inactive while paid plans cannot be bought. If one is used later, give it an end date.
3. **Legal and contact pages in RU/TR/DE:** until they are written in the admin, those URLs show English and are `noindex` (by design).
4. **Search Console:**
   - Verify the domain via DNS.
   - Submit the sitemap.
   - Request indexing for the 7 product pages and `/ru/`, `/tr/`, `/de/`.
   - Bing and Yandex Webmaster (Yandex for RU) are optional.
5. Translate the dashboard into RU/TR/DE (about 1,300 app strings) if those markets need it.
6. Optional: per-language social images; admin overrides for titles in markets where you test variants.
7. Build backlinks:
   - Local directories (AZ, TR) and partner restaurants/hotels.
   - Product Hunt / AlternativeTo listings.

---

## 11. Migrations: why they are needed, and why they are safe

| Migration | What it does | Data risk |
|---|---|---|
| `*_more_languages` (6 apps) | Changes `choices` of `language` fields to include ru/tr/de. `sqlmigrate` prints no SQL; Django keeps choices in Python only. | None |
| `marketing/0012_post_translation_group` | `ADD COLUMN translation_group varchar(80) DEFAULT '' NOT NULL` plus an index. | None (additive, empty default) |
| `*_language_hindi` (6 apps: accounts 0007, events 0003, marketing 0014, menus 0004, organizations 0003, surveys 0003) | Adds `hi` to the `choices` of `language` fields. No SQL. | None |
| `qr_management/0002_event_rsvp` | `CREATE TABLE qr_management_eventrsvp` (event registrations) with an index on (qr_code, email). | None (a new, empty table; nothing existing changes) |
| `marketing/0013_seed_draft_posts` | Fills `translation_group` only where it is empty, and only for the 4 starter posts. Adds draft posts only where the slug is free and no version of that article exists in that language. Writes cover JPEGs to `MEDIA_ROOT/public/blog/`. | None. Existing posts are never edited. The reverse migration removes only seeded drafts that were never published. |

No migration deletes or renames anything. All of them run automatically on container start (`RUN_MIGRATIONS=1`).

---

## 12. Safe production deployment

These are instructions only. Nothing has been deployed.

1. **Back up first:**
   ```bash
   ./docker/backup.sh
   ```
   Confirm that the dump passed `pg_restore --list`.
2. Merge the branch (after review) and pull on the server. **Do not edit `.env` or `docker-compose.prod.yml`.** No new environment variables are needed.
3. Deploy with the existing script, which builds CSS, compiles translations (`compilemessages` in the Dockerfile), applies migrations and waits for health:
   ```bash
   ./docker/deploy.sh
   ```
4. **Smoke tests:**
   - `https://qrumy.com/`, `/ru/`, `/tr/`, `/de/`
   - `/digital-menu/`, `/de/dynamic-qr-code-generator/`
   - `/sitemap.xml` and `/robots.txt`
   - Generate and download a static QR code on `/wifi-qr-code-generator/` without logging in.
   - Sign in with Google, open the dashboard, open a dynamic QR code and the team page.
5. **Rollback:** redeploy the previous image or commit. The new column and the draft posts are harmless to older code. Restore the backup only if data is damaged, which these migrations cannot cause.
6. Afterwards: complete the manual tasks in section 10.

---

## 13. Tests run (local, this branch)

- `pytest`: **all tests pass** (416 at the time of writing). This includes the new `test_languages_products.py`:
  - home in 5 languages
  - 7 product pages × 5 languages (status, single H1, canonical, hreflang, JSON-LD, screenshot, CTA, tracking root)
  - sitemap contents
  - unreleased modules return 404
  - fallback pages are noindex
  - the language switcher
  - drafts stay hidden, then hreflang and redirects work after publishing
  - numbered lists in blog markup
- `ruff check .`: passed.
- `lint-imports`: 1 contract kept.
- `manage.py makemigrations --check`: no changes.
- `manage.py check --deploy` with production settings: no issues.
- Manual checks (Playwright, local):
  - Product pages on desktop and mobile (390 px), with no horizontal scroll and no console errors.
  - The header at 1024, 1280 and 1440 px in all 5 languages, with no wrapping or overflow.
  - The Cyrillic cover image renders correctly.
- **Not run:** a Docker production build on this machine, Lighthouse, and real-device tests.

## 14. Event QR code and Hindi (follow-up)

- **Event QR code** is a new QR type (`event`) in QR Management, not a separate module: a public event page (date, venue + map, online link), add-to-calendar (Google, Outlook.com, `.ics` for Apple/Outlook desktop, with a one-hour alarm), RSVP with required consent and a honeypot, optional capacity, tickets with a private check-in QR code, check-in only by signed-in team members with edit rights, guest list + CSV export (audit-logged, formula-safe) on the QR code's page, an email reminder the day before and a feedback link after the event. A static version stores a VEVENT so phones offer to add it to the calendar.
- New Celery beat task `qr-event-emails` (every 15 minutes). Reminder and feedback emails need the worker, beat and Resend.
- Product page `/event-qr-code/` in all six languages, with real screenshots (`event-qr-en.webp`, `event-qr-az.webp`).
- **Hindi** (`/hi/`, `hi_IN`): public pages, the free generator, 10 tool pages and 8 product pages are translated. There are no Hindi blog posts, so `/hi/blog/` is `noindex` and not in the sitemap. Devanagari uses the system font (Noto Sans Devanagari, Nirmala UI or Kohinoor Devanagari); no new font files were added. Legal pages and the contact page have no Hindi version, so they fall back to English and are `noindex` in Hindi.
- Also fixed: the design options of the free generator (pattern, corners, frame, colours, logo) were untranslated in RU/TR/DE.
- Tests: 437 pass (`pytest`), including product pages × 6 languages with a 100–165 character description check, the new event product test, 16 event QR tests and tenant isolation tests for the new guest routes.
