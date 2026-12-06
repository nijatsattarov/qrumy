"""Product landing pages: one page per Qrumy product and search intent.

English and Azerbaijani are here; Russian, Turkish, German and Hindi are in ``content/``.
Every claim on these pages describes a feature that exists today. Titles, descriptions
and H1s can be overridden in the admin (Page SEO, page key ``product:<slug>``).
"""

from dataclasses import dataclass

from .content import page


@dataclass(frozen=True)
class Product:
    slug: str          # URL: /<slug>/
    module: str        # key in QRUMY_AVAILABLE_MODULES
    icon: str
    screen: str        # static/marketing/screens/<screen>-<lang>.webp
    wide: bool         # desktop screenshot instead of a phone screen
    related: tuple     # product slugs
    tools: tuple       # free tool slugs
    content: dict

    @property
    def url_name(self) -> str:
        return "product_" + self.slug.replace("-", "_")


def _p(title, description, h1, intro, benefits, steps, uses, faq, link_label, screen_alt):
    return page(title, description, h1, intro, steps, uses, "", faq, link_label,
                benefits=benefits, screen_alt=screen_alt)


PRODUCTS = [
    Product("dynamic-qr-code-generator", "qr", "qr", "analytics", True,
            ("multi-link-page", "digital-business-card", "digital-menu"),
            ("qr-code-generator", "url-qr-code-generator"), {
        "en": _p(
            "Dynamic QR Code Generator – Edit & Track Scans | Qrumy",
            "Create dynamic QR codes you can edit after printing. Change the link anytime, see "
            "scans by day, device and country, and manage codes with your team. Free in beta.",
            "Dynamic QR Code Generator",
            "A dynamic QR code opens a short Qrumy link that you control. Print it once, then "
            "change where it leads, pause it or see who scans it — without reprinting.",
            [("Edit after printing", "Point the same printed code to a new page, file or offer "
              "whenever you need to."),
             ("Scan analytics", "Scans by day, device, operating system, browser, country, city "
              "and campaign (UTM), with CSV export."),
             ("Control every code", "Pause a code, set an expiry date or a scan limit, and "
              "organise codes in folders with tags."),
             ("Built for volume", "Create hundreds of codes from a CSV file and download them "
              "as PNG or SVG with your colours, logo and frame.")],
            ["Create a free Qrumy account with email or Google.",
             "Choose a type — website, multi-link page, PDF, menu, vCard, WhatsApp, coupon, "
             "app download and more — and design the code.",
             "Download and print it. Change the destination and follow scans in your "
             "dashboard."],
            ["Packaging and product labels", "Posters, flyers and outdoor ads",
             "Restaurant tables and receipts", "Business cards and brochures"],
            [("What is the difference between a static and a dynamic QR code?", "A static code "
              "stores the content in the pattern and can never change. A dynamic code stores a "
              "short link, so you can edit the destination and count scans."),
             ("Will my dynamic QR codes stop working?", "No, not while the code is active in "
              "your account. You decide when to pause it or set an expiry date."),
             ("Is the dynamic QR code generator free?", "Yes. During the beta every released "
              "feature is free with fair-use limits. Paid plans will be announced well in "
              "advance."),
             ("Can my team manage the codes together?", "Yes. Invite colleagues to your "
              "organization and give each person a role, from Owner to Viewer.")],
            "Dynamic QR codes", "Qrumy analytics dashboard with scans by day"),
        "az": _p(
            "Dinamik QR Kod Generatoru – Redaktə və Skan Statistikası | Qrumy",
            "Çapdan sonra dəyişə bildiyiniz dinamik QR kodlar yaradın. Linki istənilən vaxt "
            "dəyişin, skanları gün, cihaz və ölkə üzrə görün. Beta dövründə pulsuz.",
            "Dinamik QR Kod Generatoru",
            "Dinamik QR kod sizin idarə etdiyiniz qısa Qrumy linkini açır. Bir dəfə çap edin, "
            "sonra hara apardığını dəyişin, dayandırın və ya kimin skan etdiyini görün — "
            "yenidən çap etmədən.",
            [("Çapdan sonra redaktə", "Eyni çap olunmuş kodu istədiyiniz vaxt yeni səhifəyə, "
              "fayla və ya kampaniyaya yönəldin."),
             ("Skan analitikası", "Gün, cihaz, əməliyyat sistemi, brauzer, ölkə, şəhər və "
              "kampaniya (UTM) üzrə skanlar, CSV ixracı ilə."),
             ("Hər kod nəzarətdə", "Kodu dayandırın, bitmə tarixi və ya skan limiti qoyun, "
              "kodları qovluq və teqlərlə səliqəyə salın."),
             ("Böyük həcm üçün", "CSV faylından yüzlərlə kod yaradın və onları rənginiz, "
              "loqonuz və çərçivənizlə PNG və ya SVG kimi yükləyin.")],
            ["E-poçt və ya Google ilə pulsuz Qrumy hesabı yaradın.",
             "Növü seçin — sayt, multi-link səhifəsi, PDF, menyu, vCard, WhatsApp, kupon, "
             "tətbiq yükləmə və s. — və kodu dizayn edin.",
             "Yükləyib çap edin. Ünvanı dəyişin və skanları paneldə izləyin."],
            ["Qablaşdırma və məhsul etiketləri", "Afişalar, bukletlər və açıq hava reklamı",
             "Restoran masaları və çeklər", "Vizit kartları və broşürlər"],
            [("Statik və dinamik QR kod arasında fərq nədir?", "Statik kod məzmunu naxışın "
              "özündə saxlayır və heç vaxt dəyişmir. Dinamik kod qısa link saxlayır, ona görə "
              "ünvanı dəyişə və skanları saya bilərsiniz."),
             ("Dinamik QR kodlarım işləməyi dayandıracaq?", "Xeyr, kod hesabınızda aktiv "
              "olduğu müddətcə işləyir. Nə vaxt dayandırmaq və ya bitmə tarixi qoymaq sizin "
              "qərarınızdır."),
             ("Dinamik QR kod generatoru pulsuzdur?", "Bəli. Beta dövründə buraxılan bütün "
              "funksiyalar ədalətli istifadə limitləri ilə pulsuzdur. Ödənişli planlar "
              "əvvəlcədən elan olunacaq."),
             ("Komandam kodları birlikdə idarə edə bilər?", "Bəli. Həmkarlarınızı təşkilata "
              "dəvət edin və hər kəsə Sahibdən İzləyiciyə qədər rol verin.")],
            "Dinamik QR kodlar", "Günlər üzrə skanları göstərən Qrumy analitika paneli"),
    }),
    Product("digital-business-card", "cards", "user", "card", False,
            ("dynamic-qr-code-generator", "multi-link-page", "event-lead-capture"),
            ("vcard-qr-code-generator", "phone-qr-code-generator"), {
        "en": _p(
            "Digital Business Card with QR Code – Qrumy Card",
            "Create a digital business card with a QR code: photo, phones, email, website, "
            "map, social links and a gallery. Contacts saved in one tap. Free during the beta.",
            "Digital Business Card with QR Code",
            "Qrumy Card is a mobile contact page for a person or a company. One QR code on "
            "your badge, desk or paper card opens it, and visitors save your contact to their "
            "phone in one tap.",
            [("Save contact in one tap", "Visitors add your name, phones, email and company to "
              "their contacts without typing."),
             ("Always up to date", "Change your title, number or photo once — every printed "
              "QR code shows the new details."),
             ("Your look", "Four templates (Classic, Modern, Bold, Minimal) in your colour, "
              "with photo or logo and a cover image."),
             ("See what works", "Daily views, saved contacts and link clicks for each card.")],
            ["Create a card for a person or a company in the six-step editor.",
             "Add contacts, address and map, social links and up to 12 gallery photos.",
             "Publish and share the QR code or link on cards, badges, email signatures and "
             "your stand."],
            ["Sales teams and managers", "Real estate and insurance agents",
             "Freelancers and consultants", "Exhibitions and conferences"],
            [("What is a digital business card?", "A mobile web page with your contact "
              "details that people open by scanning a QR code or tapping a link — no app "
              "needed."),
             ("How is it different from a vCard QR code?", "A vCard QR code stores fixed "
              "details inside the pattern. A Qrumy Card is a page you can edit any time, with "
              "photos, social links, a map and statistics."),
             ("Do people need an app to save my contact?", "No. The card opens in the phone's "
              "browser and “Save contact” works on iPhone and Android."),
             ("Can I make cards for my whole team?", "Yes. Create a card for each colleague or "
              "a company card in the same organization.")],
            "Digital business card", "Qrumy Card digital business card on a phone"),
        "az": _p(
            "QR Kodlu Rəqəmsal Vizit Kartı – Qrumy Card",
            "QR kodlu rəqəmsal vizit kartı yaradın: foto, telefonlar, e-poçt, sayt, xəritə, "
            "sosial linklər və qalereya. Əlaqə bir toxunuşla yadda saxlanılır. Betada pulsuz.",
            "QR Kodlu Rəqəmsal Vizit Kartı",
            "Qrumy Card şəxs və ya şirkət üçün mobil əlaqə səhifəsidir. Beyc, masa və ya kağız "
            "kart üzərindəki bir QR kod onu açır, ziyarətçi isə əlaqəni bir toxunuşla "
            "telefonuna yazır.",
            [("Bir toxunuşla yadda saxlama", "Ziyarətçilər adınızı, telefonlarınızı, "
              "e-poçtunuzu və şirkətinizi yazmadan kontaktlarına əlavə edir."),
             ("Həmişə aktual", "Vəzifə, nömrə və ya fotonu bir dəfə dəyişin — bütün çap "
              "olunmuş QR kodlar yeni məlumatı göstərir."),
             ("Sizin üslub", "Dörd şablon (Classic, Modern, Bold, Minimal), sizin rənginiz, "
              "foto və ya loqo və örtük şəkli."),
             ("Nəyin işlədiyini görün", "Hər kart üçün gündəlik baxışlar, yadda saxlamalar və "
              "link klikləri.")],
            ["Altı addımlı redaktorda şəxs və ya şirkət üçün kart yaradın.",
             "Əlaqələri, ünvan və xəritəni, sosial linkləri və 12-yə qədər qalereya fotosunu "
             "əlavə edin.",
             "Dərc edin və QR kodu və ya linki kartlarda, beyclərdə, e-poçt imzasında və "
             "stendinizdə paylaşın."],
            ["Satış komandaları və menecerlər", "Daşınmaz əmlak və sığorta agentləri",
             "Frilanserlər və məsləhətçilər", "Sərgilər və konfranslar"],
            [("Rəqəmsal vizit kartı nədir?", "QR kodu skan etməklə və ya linkə toxunmaqla "
              "açılan, əlaqə məlumatlarınız olan mobil veb səhifədir — tətbiq lazım deyil."),
             ("vCard QR kodundan fərqi nədir?", "vCard QR kodu sabit məlumatı naxışın içində "
              "saxlayır. Qrumy Card isə istənilən vaxt dəyişə biləcəyiniz, foto, sosial link, "
              "xəritə və statistikası olan səhifədir."),
             ("Əlaqəni saxlamaq üçün tətbiq lazımdır?", "Xeyr. Kart telefonun brauzerində "
              "açılır, “Kontaktı yadda saxla” iPhone və Android-də işləyir."),
             ("Bütün komandam üçün kart yarada bilərəm?", "Bəli. Eyni təşkilatda hər həmkar "
              "üçün ayrıca kart və ya şirkət kartı yaradın.")],
            "Rəqəmsal vizit kartı", "Telefonda Qrumy Card rəqəmsal vizit kartı"),
    }),
    Product("digital-menu", "menus", "menu-book", "menu", False,
            ("dynamic-qr-code-generator", "qr-code-survey", "multi-link-page"),
            ("wifi-qr-code-generator", "qr-code-generator"), {
        "en": _p(
            "Digital Menu QR Code for Restaurants & Cafés | Qrumy",
            "Create an interactive restaurant QR menu with photos, prices, variants and "
            "allergen tags. Update dishes and prices without reprinting. Free during the beta.",
            "Digital Menu with QR Code for Restaurants",
            "Guests scan the code on the table and browse a fast mobile menu with photos. You "
            "change dishes, prices and “sold out” labels in seconds — the printed QR code "
            "stays the same.",
            [("Built for phones", "Categories, search, photos and three layouts: list with "
              "photos, photo grid or compact."),
             ("Real menu details", "Prices and discount prices, sizes and extras, and labels "
              "like vegan, spicy, gluten-free or chef's choice."),
             ("Your brand and currency", "Logo, cover image, colour and currency (AZN, USD, "
              "EUR and more)."),
             ("Venue info in the same place", "Address, phone, opening hours and the Wi-Fi "
              "name and password for guests.")],
            ["Create a menu and add categories and dishes with photos and prices.",
             "Choose the layout, colour and language of the menu buttons.",
             "Print the QR code on table tents, the door or receipts — and edit the menu any "
             "time."],
            ["Restaurants and cafés", "Bars and coffee shops", "Hotels and room service",
             "Food courts and delivery flyers"],
            [("Is this a PDF menu?", "No. It is an interactive mobile menu with search, "
              "categories and photos. If you prefer, Qrumy can also link a QR code to a PDF "
              "menu."),
             ("Do I need to reprint the QR code when prices change?", "No. Edit the menu in "
              "your dashboard; the printed code always opens the latest version."),
             ("Can I mark dishes as sold out?", "Yes. Mark an item as sold out for today or "
              "hide it without deleting it."),
             ("Can the menu be in several languages?", "Each menu has its own language for "
              "buttons and labels. Create one menu per language and link them as you need.")],
            "Digital menu", "Interactive Qrumy digital menu on a phone"),
        "az": _p(
            "Restoran və Kafelər üçün QR Kodlu Rəqəmsal Menyu | Qrumy",
            "Foto, qiymət, variant və etiketləri olan interaktiv QR menyu yaradın. Yeməkləri "
            "və qiymətləri yenidən çap etmədən dəyişin. Beta dövründə pulsuz.",
            "Restoranlar üçün QR Kodlu Rəqəmsal Menyu",
            "Qonaq masadakı kodu skan edir və fotolu, sürətli mobil menyuya baxır. Siz "
            "yeməkləri, qiymətləri və “bitib” etiketlərini saniyələr içində dəyişirsiniz — "
            "çap olunmuş QR kod isə eyni qalır.",
            [("Telefon üçün hazırlanıb", "Kateqoriyalar, axtarış, fotolar və üç görünüş: "
              "fotolu siyahı, foto şəbəkəsi və ya kompakt."),
             ("Real menyu detalları", "Qiymət və endirimli qiymət, ölçü və əlavələr, vegan, "
              "acılı, qlütensiz və ya aşpazın seçimi kimi etiketlər."),
             ("Sizin brend və valyuta", "Loqo, örtük şəkli, rəng və valyuta (AZN, USD, EUR "
              "və s.)."),
             ("Məkan məlumatı bir yerdə", "Ünvan, telefon, iş saatları və qonaqlar üçün Wi-Fi "
              "adı və şifrəsi.")],
            ["Menyu yaradın, kateqoriyaları və yeməkləri foto və qiymətlə əlavə edin.",
             "Görünüşü, rəngi və menyu düymələrinin dilini seçin.",
             "QR kodu masa kartlarına, qapıya və ya çeklərə çap edin — menyunu istənilən vaxt "
             "dəyişin."],
            ["Restoranlar və kafelər", "Barlar və qəhvəxanalar", "Otellər və otaq servisi",
             "Food court-lar və çatdırılma bukletləri"],
            [("Bu PDF menyudur?", "Xeyr. Axtarış, kateqoriya və fotoları olan interaktiv mobil "
              "menyudur. İstəsəniz Qrumy QR kodu PDF menyuya da bağlaya bilir."),
             ("Qiymət dəyişəndə QR kodu yenidən çap etməliyəm?", "Xeyr. Menyunu paneldə "
              "dəyişin; çap olunmuş kod həmişə son versiyanı açır."),
             ("Yeməyi “bitib” kimi qeyd edə bilərəm?", "Bəli. Məhsulu bu gün üçün bitib kimi "
              "qeyd edin və ya silmədən gizlədin."),
             ("Menyu bir neçə dildə ola bilər?", "Hər menyunun düymə və etiketlər üçün öz "
              "dili var. Hər dil üçün ayrıca menyu yaradıb lazım olduğu kimi bağlayın.")],
            "Rəqəmsal menyu", "Telefonda interaktiv Qrumy rəqəmsal menyusu"),
    }),
    Product("qr-code-survey", "surveys", "message", "survey", False,
            ("digital-menu", "qr-code-asset-management", "dynamic-qr-code-generator"),
            ("email-qr-code-generator", "url-qr-code-generator"), {
        "en": _p(
            "QR Code Survey & Customer Feedback Tool | Qrumy",
            "Collect customer feedback with QR code surveys. NPS, CSAT, CES, star ratings and "
            "14 question types; results arrive live with scores and CSV export. Free in beta.",
            "QR Code Surveys for Customer Feedback",
            "Put a short survey where the experience happens — at the counter, on the table, "
            "in the room or on the receipt. Customers scan and answer in seconds; you see "
            "scores and comments as they arrive.",
            [("Ready-made scores", "Net Promoter Score (NPS), customer satisfaction (CSAT) "
              "and customer effort (CES), calculated for you."),
             ("14 question types", "Ratings, stars, single and multiple choice, dropdown, "
              "yes/no, short and long text, dates and contact details."),
             ("One survey, many channels", "QR code, direct link or an embed on your "
              "website, with your logo and colour."),
             ("Act on feedback", "Assign responses to colleagues, tag them, mark them resolved "
              "and export everything to CSV.")],
            ["Create a survey from scratch or start with an NPS or satisfaction question.",
             "Publish it and print the QR code, or share the link and website embed.",
             "Watch results by question, follow up on comments and export the answers."],
            ["Restaurants and hotels", "Retail stores", "Clinics and service desks",
             "Events and training sessions"],
            [("How do QR code surveys work?", "Customers scan the code with their phone camera "
              "and the survey opens in the browser — no app or account needed."),
             ("Can feedback be anonymous?", "Yes. You decide whether to ask for contact "
              "details: required, optional or not at all."),
             ("What is NPS?", "Net Promoter Score asks how likely people are to recommend you "
              "on a 0–10 scale; Qrumy calculates the score automatically."),
             ("Can I embed the survey on my website?", "Yes. Every survey has a QR code, a "
              "direct link and website embed code.")],
            "QR code surveys", "Qrumy customer feedback survey on a phone"),
        "az": _p(
            "QR Kod ilə Sorğu və Müştəri Rəyi | Qrumy",
            "QR kodlu sorğularla müştəri rəyi toplayın. NPS, CSAT, CES, ulduz reytinqi və 14 "
            "sual növü; nəticələr ballarla dərhal gəlir, CSV ixracı var. Betada pulsuz.",
            "Müştəri Rəyi üçün QR Kodlu Sorğular",
            "Qısa sorğunu təcrübənin baş verdiyi yerə qoyun — kassaya, masaya, otağa və ya "
            "çekə. Müştəri skan edib saniyələr içində cavab verir, siz isə balları və şərhləri "
            "dərhal görürsünüz.",
            [("Hazır göstəricilər", "Net Promoter Score (NPS), müştəri məmnuniyyəti (CSAT) və "
              "müştəri səyi (CES) avtomatik hesablanır."),
             ("14 sual növü", "Reytinq, ulduz, tək və çox seçim, açılan siyahı, bəli/xeyr, "
              "qısa və uzun mətn, tarix və əlaqə məlumatları."),
             ("Bir sorğu, çox kanal", "QR kod, birbaşa link və ya saytınızda yerləşdirmə — "
              "loqonuz və rənginizlə."),
             ("Rəyə görə hərəkət edin", "Cavabları həmkarlara təyin edin, teq qoyun, həll "
              "olundu kimi qeyd edin və hamısını CSV-yə ixrac edin.")],
            ["Sıfırdan sorğu yaradın və ya NPS, məmnuniyyət sualı ilə başlayın.",
             "Dərc edin və QR kodu çap edin, ya da linki və sayt kodunu paylaşın.",
             "Nəticələri suallar üzrə izləyin, şərhlərə cavab verin və cavabları ixrac edin."],
            ["Restoranlar və otellər", "Pərakəndə mağazalar", "Klinikalar və xidmət "
             "mərkəzləri", "Tədbirlər və təlimlər"],
            [("QR kodlu sorğular necə işləyir?", "Müştəri kodu telefon kamerası ilə skan edir "
              "və sorğu brauzerdə açılır — tətbiq və ya hesab lazım deyil."),
             ("Rəy anonim ola bilər?", "Bəli. Əlaqə məlumatını soruşub-soruşmamağa siz qərar "
              "verirsiniz: məcburi, istəyə bağlı və ya heç."),
             ("NPS nədir?", "Net Promoter Score insanların sizi tövsiyə etmə ehtimalını 0–10 "
              "şkalası ilə ölçür; Qrumy balı avtomatik hesablayır."),
             ("Sorğunu saytımda yerləşdirə bilərəm?", "Bəli. Hər sorğunun QR kodu, birbaşa "
              "linki və sayt üçün yerləşdirmə kodu var.")],
            "QR kodlu sorğular", "Telefonda Qrumy müştəri rəyi sorğusu"),
    }),
    Product("event-lead-capture", "events", "calendar", "event", False,
            ("digital-business-card", "qr-code-survey", "dynamic-qr-code-generator"),
            ("vcard-qr-code-generator", "whatsapp-qr-code-generator"), {
        "en": _p(
            "Event & Trade Show Lead Capture with QR Codes | Qrumy",
            "Capture leads at trade shows and events with a QR code: visitors leave their "
            "details in a short form, you qualify them and export to your CRM. Free in beta.",
            "Trade Show and Event Lead Capture",
            "Visitors scan the QR code at your stand and leave their details in a short form. "
            "No lost business cards, no retyping notes after the fair — every lead is in one "
            "place, ready for follow-up.",
            [("Collection points", "A separate QR code for each stand, exhibitor company or "
              "sales person, so you know who brought each lead."),
             ("Instant follow-up", "An email for every new lead; exhibitors get their own "
              "private link to see their leads."),
             ("Qualify on the spot", "Mark leads hot, warm or cold and move them from new to "
              "contacted, qualified and won."),
             ("Export to your CRM", "Download all leads as CSV after the event, with "
              "interests, notes and consent.")],
            ["Create the event and choose which fields to ask: phone, company, job title, "
             "interests, message.",
             "Add collection points and print their QR codes for stands, badges or flyers.",
             "Follow up from the lead list with tasks, then export to your CRM."],
            ["Exhibitors at trade shows", "Conference and event organisers",
             "B2B sales teams", "Product launches and open days"],
            [("Do visitors need an app?", "No. They scan with the phone camera and the form "
              "opens in the browser."),
             ("Is consent collected?", "Yes. The form has a required consent checkbox with "
              "your own text, and consent is stored with each lead."),
             ("Can an organiser give each exhibitor their own leads?", "Yes. Create a "
              "collection point per exhibitor and share its private lead page."),
             ("Which CRMs are supported?", "Leads export to CSV, which every major CRM and "
              "spreadsheet can import.")],
            "Event lead capture", "Qrumy event lead capture form on a phone"),
        "az": _p(
            "Sərgi və Tədbirlərdə QR Kodla Müştəri Toplama | Qrumy",
            "Sərgi və tədbirlərdə QR kodla müraciət toplayın: ziyarətçi qısa formada məlumat "
            "qoyur, siz qiymətləndirib CRM-ə ixrac edirsiniz. Beta dövründə pulsuz.",
            "Sərgi və Tədbirlərdə Müştəri Toplama",
            "Ziyarətçi stendinizdəki QR kodu skan edib qısa formada məlumatını qoyur. İtən "
            "vizit kartları, sərgidən sonra qeydlərin yenidən yazılması yoxdur — hər müraciət "
            "bir yerdədir.",
            [("Toplama nöqtələri", "Hər stend, iştirakçı şirkət və ya satış təmsilçisi üçün "
              "ayrıca QR — hər müraciətin mənbəyi bəllidir."),
             ("Dərhal əlaqə", "Hər yeni müraciət üçün e-poçt; iştirakçılar öz müraciətlərini "
              "görmək üçün gizli link alır."),
             ("Yerindəcə qiymətləndirin", "Müraciəti isti, ilıq və ya soyuq kimi qeyd edin və "
              "“yeni”dən “əlaqə saxlanıldı”, “uyğun” və “qazanıldı”ya keçirin."),
             ("CRM-ə ixrac", "Tədbirdən sonra bütün müraciətləri maraqlar, qeydlər və razılıqla "
              "birlikdə CSV-də yükləyin.")],
            ["Tədbir yaradın və hansı sahələri soruşacağınızı seçin: telefon, şirkət, vəzifə, "
             "maraqlar, mesaj.",
             "Toplama nöqtələri əlavə edin və QR kodlarını stend, beyc və ya bukletlər üçün "
             "çap edin.",
             "Müraciət siyahısından tapşırıqlarla əlaqə saxlayın, sonra CRM-ə ixrac edin."],
            ["Sərgi iştirakçıları", "Konfrans və tədbir təşkilatçıları", "B2B satış "
             "komandaları", "Məhsul təqdimatları və açıq qapı günləri"],
            [("Ziyarətçiyə tətbiq lazımdır?", "Xeyr. Telefon kamerası ilə skan edir, forma "
              "brauzerdə açılır."),
             ("Razılıq toplanır?", "Bəli. Formada sizin mətninizlə məcburi razılıq qutusu var "
              "və razılıq hər müraciətlə saxlanılır."),
             ("Təşkilatçı hər iştirakçıya öz müraciətlərini verə bilər?", "Bəli. Hər iştirakçı "
              "üçün toplama nöqtəsi yaradın və onun gizli müraciət səhifəsini paylaşın."),
             ("Hansı CRM-lər dəstəklənir?", "Müraciətlər CSV-yə ixrac olunur — bütün əsas "
              "CRM-lər və cədvəllər onu qəbul edir.")],
            "Tədbirlərdə müştəri toplama", "Telefonda Qrumy tədbir müraciət forması"),
    }),
    Product("qr-code-asset-management", "assets", "box", "asset", False,
            ("qr-code-survey", "dynamic-qr-code-generator", "digital-menu"),
            ("text-qr-code-generator", "qr-code-generator"), {
        "en": _p(
            "QR Code Asset Management & Maintenance Tracking | Qrumy",
            "Track equipment with QR code labels: asset profiles, locations, maintenance logs, "
            "documents and fault reports from a scan — no app needed. Free during the beta.",
            "QR Code Asset Management and Fault Reporting",
            "Stick a QR label on every machine, room or device. Anyone who notices a problem "
            "scans it and reports it in seconds; your team sees the full history of each asset "
            "in one place.",
            [("Fault reports by QR", "Category, priority and a photo — the responsible people "
              "are notified, urgent reports by email."),
             ("Locations and responsibility", "A tree of buildings, floors and rooms, and a "
              "responsible person for every asset."),
             ("Maintenance log and documents", "Service records, manuals and invoices kept "
              "privately with each asset."),
             ("Inventory export", "The full asset list to CSV in one click, with codes, "
              "categories and locations.")],
            ["Add your assets with codes, categories, locations and responsible people.",
             "Print the QR labels and stick them on equipment, rooms and vehicles.",
             "Receive fault reports, log maintenance and follow each asset's history."],
            ["Facility management", "Hotels and offices", "Schools and universities",
             "Factories and workshops"],
            [("Do reporters need an account or an app?", "No. Guests, students or staff scan "
              "the label and the report form opens in the browser."),
             ("What do people see when they scan a label?", "You choose: a public profile with "
              "basic information and the report button, or only the report form."),
             ("Are documents visible to the public?", "No. Manuals, invoices and service "
              "records are private to your team."),
             ("Can I import my existing inventory?", "Asset codes are generated automatically "
              "or you can use your own; the full list exports to CSV.")],
            "QR asset management", "Qrumy equipment fault report form on a phone"),
        "az": _p(
            "QR Kodla Avadanlıq Uçotu və Texniki Xidmət | Qrumy",
            "Avadanlığı QR etiketlərlə izləyin: aktiv profilləri, məkanlar, texniki xidmət "
            "jurnalı, sənədlər və skanla nasazlıq bildirişi — tətbiqsiz. Betada pulsuz.",
            "QR Kodla Avadanlıq Uçotu və Nasazlıq Bildirişi",
            "Hər maşına, otağa və cihaza QR etiket yapışdırın. Problemi görən istənilən şəxs "
            "onu skan edib saniyələr içində bildirir; komandanız hər avadanlığın tam "
            "tarixçəsini bir yerdə görür.",
            [("QR ilə nasazlıq bildirişi", "Kateqoriya, prioritet və foto — məsul şəxslər xəbər "
              "tutur, təcili hallar e-poçtla."),
             ("Məkanlar və məsuliyyət", "Bina, mərtəbə və otaq ağacı; hər avadanlıq üçün məsul "
              "şəxs."),
             ("Texniki xidmət jurnalı və sənədlər", "Servis qeydləri, təlimatlar və qaimələr "
              "hər avadanlıqda gizli saxlanılır."),
             ("İnventar ixracı", "Bütün avadanlıq siyahısı kod, kateqoriya və məkanlarla bir "
              "kliklə CSV-də.")],
            ["Avadanlıqları kod, kateqoriya, məkan və məsul şəxslə əlavə edin.",
             "QR etiketləri çap edib avadanlıq, otaq və nəqliyyat vasitələrinə yapışdırın.",
             "Nasazlıq bildirişlərini qəbul edin, texniki xidməti qeyd edin və tarixçəni "
             "izləyin."],
            ["Obyekt idarəçiliyi", "Otellər və ofislər", "Məktəblər və universitetlər",
             "Zavodlar və emalatxanalar"],
            [("Bildiriş göndərənə hesab və ya tətbiq lazımdır?", "Xeyr. Qonaq, tələbə və ya "
              "işçi etiketi skan edir, bildiriş forması brauzerdə açılır."),
             ("Etiketi skan edən nə görür?", "Siz seçirsiniz: əsas məlumat və bildiriş düyməsi "
              "olan ictimai profil və ya yalnız bildiriş forması."),
             ("Sənədləri hamı görür?", "Xeyr. Təlimatlar, qaimələr və servis qeydləri yalnız "
              "komandanız üçündür."),
             ("Mövcud inventarımı əlavə edə bilərəm?", "Aktiv kodları avtomatik yaradılır və "
              "ya öz kodlarınızdan istifadə edirsiniz; bütün siyahı CSV-yə ixrac olunur.")],
            "QR avadanlıq uçotu", "Telefonda Qrumy avadanlıq nasazlıq bildirişi forması"),
    }),
    Product("multi-link-page", "qr", "share", "links", False,
            ("digital-business-card", "dynamic-qr-code-generator", "digital-menu"),
            ("url-qr-code-generator", "whatsapp-qr-code-generator"), {
        "en": _p(
            "Multi-Link Page with QR Code – Link in Bio | Qrumy",
            "Put all your links on one mobile page with a QR code: Instagram, TikTok, "
            "WhatsApp, delivery apps, website and more. Edit links anytime. Free during beta.",
            "Multi-Link Page with QR Code",
            "One QR code opens a clean mobile page with all your links — social profiles, "
            "WhatsApp, delivery apps, booking and your website. Change the links whenever you "
            "like; the printed code stays the same.",
            [("All links on one page", "Social profiles, messengers, delivery and booking "
              "apps, files and your website."),
             ("Recognisable icons", "Platform icons and colours for Instagram, TikTok, "
              "WhatsApp and many more, with your own button texts."),
             ("Edit after printing", "Add, remove or reorder links in your dashboard — no "
              "new QR code needed."),
             ("Scan statistics", "See how many people open your page by day, device and "
              "country.")],
            ["Create a dynamic QR code and choose “Multi-link & social”.",
             "Add a title, a short description and your links.",
             "Print the QR code on your door, packaging or menu, or use the link in your "
             "social bio."],
            ["Cafés, shops and salons", "Creators and freelancers", "Events and venues",
             "Packaging and flyers"],
            [("What is a multi-link page?", "A single mobile page that lists several links, "
              "often called a “link in bio” page. One QR code or link opens all of them."),
             ("Can I use it as my Instagram bio link?", "Yes. Every page has a short link "
              "you can paste into any social profile, as well as a QR code."),
             ("Can I change the links later?", "Yes. It is a dynamic QR code, so you can edit "
              "the page at any time."),
             ("Is it different from a digital business card?", "A multi-link page focuses on "
              "links. A Qrumy Card is a full contact page with “Save contact”, photo, map and "
              "gallery.")],
            "Multi-link page", "Qrumy multi-link page with social links on a phone"),
        "az": _p(
            "QR Kodlu Multi-Link Səhifəsi – Bütün Linklər Bir Yerdə | Qrumy",
            "Bütün linklərinizi QR kodlu bir mobil səhifədə toplayın: Instagram, TikTok, "
            "WhatsApp, çatdırılma tətbiqləri, sayt və s. Linkləri istənilən vaxt dəyişin.",
            "QR Kodlu Multi-Link Səhifəsi",
            "Bir QR kod bütün linkləriniz olan səliqəli mobil səhifəni açır — sosial "
            "profillər, WhatsApp, çatdırılma tətbiqləri, rezervasiya və saytınız. Linkləri "
            "istədiyiniz vaxt dəyişin, çap olunmuş kod eyni qalır.",
            [("Bütün linklər bir səhifədə", "Sosial profillər, messencerlər, çatdırılma və "
              "rezervasiya tətbiqləri, fayllar və saytınız."),
             ("Tanış ikonlar", "Instagram, TikTok, WhatsApp və bir çox platforma üçün ikon və "
              "rənglər, öz düymə mətnlərinizlə."),
             ("Çapdan sonra redaktə", "Linkləri paneldə əlavə edin, silin və ya sıralayın — "
              "yeni QR kod lazım deyil."),
             ("Skan statistikası", "Səhifənizi neçə nəfərin açdığını gün, cihaz və ölkə üzrə "
              "görün.")],
            ["Dinamik QR kod yaradın və “Multi-link və sosial” növünü seçin.",
             "Başlıq, qısa təsvir və linklərinizi əlavə edin.",
             "QR kodu qapıya, qablaşdırmaya və ya menyuya çap edin, linki isə sosial bio-da "
             "istifadə edin."],
            ["Kafelər, mağazalar və salonlar", "Kontent yaradıcıları və frilanserlər",
             "Tədbirlər və məkanlar", "Qablaşdırma və bukletlər"],
            [("Multi-link səhifəsi nədir?", "Bir neçə linki göstərən tək mobil səhifədir, "
              "çox vaxt “link in bio” adlanır. Bir QR kod və ya link hamısını açır."),
             ("Onu Instagram bio linki kimi istifadə edə bilərəm?", "Bəli. Hər səhifənin "
              "istənilən sosial profilə yapışdıra biləcəyiniz qısa linki və QR kodu var."),
             ("Linkləri sonra dəyişə bilərəm?", "Bəli. Bu dinamik QR koddur, səhifəni "
              "istənilən vaxt redaktə edə bilərsiniz."),
             ("Rəqəmsal vizit kartından fərqi nədir?", "Multi-link səhifəsi linklərə "
              "fokuslanır. Qrumy Card isə “Kontaktı yadda saxla”, foto, xəritə və qalereyası "
              "olan tam əlaqə səhifəsidir.")],
            "Multi-link səhifəsi", "Telefonda sosial linkləri olan Qrumy multi-link səhifəsi"),
    }),
    Product("event-qr-code", "qr", "ticket", "event-qr", False,
            ("event-lead-capture", "qr-code-survey", "dynamic-qr-code-generator"),
            ("location-qr-code-generator", "url-qr-code-generator"), {
        "en": _p(
            "Event QR Code – RSVP, Add to Calendar & Check-in | Qrumy",
            "Create an event QR code: guests RSVP in one scan, add the event to Google, Apple "
            "or Outlook calendar, get a ticket for check-in and a reminder. Free in beta.",
            "Event QR Code with RSVP and Check-in",
            "One scan opens your event page: date, venue, map and online link. Guests RSVP, "
            "add the event to their calendar and get a ticket with a QR code that your team "
            "scans at the door.",
            [("RSVP in one scan", "Guests register with name and email on their own phone — "
              "no app. Set a number of places and registration closes when it is full."),
             ("Add to any calendar", "Google Calendar and Outlook.com links and an .ics file "
              "for Apple Calendar and Outlook desktop, in the right time zone."),
             ("Tickets and check-in", "Every guest gets a ticket with a personal QR code. Your "
              "team scans it with a phone camera and taps “Check in”."),
             ("Reminders and feedback", "An automatic email reminder the day before, and a "
              "feedback link after the event — for example a Qrumy survey.")],
            ["Create a dynamic QR code and choose “Event”: name, date, time zone, venue or "
             "online link.",
             "Turn on RSVPs, set the number of places and add a feedback link if you like.",
             "Print the code on invitations, posters and badges. Follow registrations and "
             "check-ins on the QR code's page and export them as CSV."],
            ["Meetups, workshops and conferences", "Restaurant and hotel events",
             "School, university and community events", "Product launches and open days"],
            [("What is an event QR code?", "A QR code that opens an event page with the date, "
              "place and details, where guests can RSVP, add the event to their calendar and "
              "get a ticket."),
             ("Can guests add the event to their calendar?", "Yes. The page has buttons for "
              "Google Calendar and Outlook.com and an .ics file that works with Apple Calendar, "
              "Outlook desktop and other calendar apps."),
             ("How does check-in work?", "Each guest gets a ticket link with a QR code. A team "
              "member signed in to Qrumy scans it with the phone camera and taps “Check in”. "
              "You can also check guests in from the list in the dashboard."),
             ("Can I use my own ticketing page?", "Yes. Add an external registration link and "
              "the page shows a “Register” button instead of Qrumy RSVPs."),
             ("Is there a static version?", "Yes. A static event QR code stores the event "
              "itself, so phones offer to add it to the calendar. It has no RSVP, tickets or "
              "statistics.")],
            "Event QR code", "Qrumy event page with RSVP and add-to-calendar on a phone"),
        "az": _p(
            "Tədbir QR Kodu – Qeydiyyat, Təqvimə Əlavə və Check-in | Qrumy",
            "Tədbir QR kodu yaradın: qonaqlar bir skanla qeydiyyatdan keçir, tədbiri Google, "
            "Apple və ya Outlook təqviminə əlavə edir, bilet və xatırlatma alır. Betada pulsuz.",
            "Qeydiyyat və Check-in ilə Tədbir QR Kodu",
            "Bir skan tədbir səhifənizi açır: tarix, məkan, xəritə və onlayn link. Qonaqlar "
            "qeydiyyatdan keçir, tədbiri təqvimə əlavə edir və girişdə komandanızın skan "
            "etdiyi QR kodlu bilet alır.",
            [("Bir skanla qeydiyyat", "Qonaqlar öz telefonlarında ad və e-poçtla qeydiyyatdan "
              "keçir — tətbiq lazım deyil. Yer sayını təyin edin, dolanda qeydiyyat bağlanır."),
             ("İstənilən təqvimə", "Google Calendar və Outlook.com linkləri, Apple Calendar və "
              "Outlook üçün .ics faylı — düzgün saat qurşağında."),
             ("Bilet və check-in", "Hər qonaq şəxsi QR kodlu bilet alır. Komandanız onu telefon "
              "kamerası ilə skan edib “Check-in” düyməsinə toxunur."),
             ("Xatırlatma və rəy", "Bir gün əvvəl avtomatik e-poçt xatırlatması, tədbirdən sonra "
              "isə rəy linki — məsələn, Qrumy sorğusu.")],
            ["Dinamik QR kod yaradın və “Tədbir” növünü seçin: ad, tarix, saat qurşağı, məkan "
             "və ya onlayn link.",
             "Qeydiyyatı aktiv edin, yer sayını və istəsəniz rəy linkini əlavə edin.",
             "Kodu dəvətnamələrə, afişalara və bəyclərə çap edin. Qeydiyyat və check-in-ləri "
             "QR kodun səhifəsində izləyin və CSV kimi yükləyin."],
            ["Görüşlər, vorkşoplar və konfranslar", "Restoran və otel tədbirləri",
             "Məktəb, universitet və icma tədbirləri", "Məhsul təqdimatları və açıq qapı günləri"],
            [("Tədbir QR kodu nədir?", "Tarix, məkan və təfərrüatların olduğu tədbir səhifəsini "
              "açan QR koddur. Qonaqlar orada qeydiyyatdan keçir, tədbiri təqvimə əlavə edir və "
              "bilet alır."),
             ("Qonaqlar tədbiri təqvimə əlavə edə bilər?", "Bəli. Səhifədə Google Calendar və "
              "Outlook.com düymələri, həmçinin Apple Calendar, Outlook və digər təqvimlərlə "
              "işləyən .ics faylı var."),
             ("Check-in necə işləyir?", "Hər qonaq QR kodlu bilet linki alır. Qrumy-yə daxil "
              "olmuş komanda üzvü onu telefon kamerası ilə skan edib “Check-in” düyməsinə "
              "toxunur. Qonaqları paneldəki siyahıdan da qeyd edə bilərsiniz."),
             ("Öz bilet satışı səhifəmdən istifadə edə bilərəm?", "Bəli. Xarici qeydiyyat linki "
              "əlavə edin, səhifədə Qrumy qeydiyyatı əvəzinə “Qeydiyyat” düyməsi görünəcək."),
             ("Statik versiyası var?", "Bəli. Statik tədbir QR kodu tədbirin özünü saxlayır, "
              "telefon onu təqvimə əlavə etməyi təklif edir. Qeydiyyat, bilet və statistika "
              "olmur.")],
            "Tədbir QR kodu", "Telefonda qeydiyyat və təqvimə əlavə düymələri olan Qrumy "
            "tədbir səhifəsi"),
    }),
]


def _add_languages() -> None:
    from .content import products_de, products_hi, products_ru, products_tr

    for module, lang in ((products_ru, "ru"), (products_tr, "tr"), (products_de, "de"),
                         (products_hi, "hi")):
        for product in PRODUCTS:
            product.content[lang] = module.PRODUCTS[product.slug]


_add_languages()
PRODUCTS_BY_SLUG = {p.slug: p for p in PRODUCTS}


def content(product: Product, language: str) -> dict:
    return product.content.get(language) or product.content["en"]


def screen_url(product: Product, language: str) -> str:
    """The screenshot in the page language (Azerbaijani screens for az, English otherwise)."""
    lang = "az" if language == "az" else "en"
    return f"marketing/screens/{product.screen}-{lang}.webp"
