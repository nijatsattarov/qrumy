from . import product as _p

PRODUCTS = {
    "dynamic-qr-code-generator": _p(
        "Dinamik QR Kod Oluşturucu – Düzenle, Taramaları İzle | Qrumy",
        "Baskıdan sonra düzenleyebileceğiniz dinamik QR kodlar oluşturun. Bağlantıyı "
        "değiştirin, taramaları gün, cihaz ve ülkeye göre görün. Beta süresince ücretsiz.",
        "Dinamik QR Kod Oluşturucu",
        "Dinamik QR kod, sizin yönettiğiniz kısa bir Qrumy bağlantısını açar. Bir kez basın; "
        "sonra nereye gittiğini değiştirin, duraklatın veya kimin taradığını görün — yeniden "
        "basmadan.",
        [("Baskıdan sonra düzenleme", "Aynı basılı kodu istediğiniz zaman yeni bir sayfaya, "
          "dosyaya veya kampanyaya yönlendirin."),
         ("Tarama analizi", "Gün, cihaz, işletim sistemi, tarayıcı, ülke, şehir ve kampanyaya "
          "(UTM) göre taramalar, CSV dışa aktarımıyla."),
         ("Her kod kontrol altında", "Kodu duraklatın, bitiş tarihi veya tarama sınırı koyun, "
          "klasör ve etiketlerle düzenleyin."),
         ("Yüksek hacim için", "CSV dosyasından yüzlerce kod oluşturun; renk, logo ve "
          "çerçevenizle PNG veya SVG indirin.")],
        ["E-posta veya Google ile ücretsiz Qrumy hesabı oluşturun.",
         "Türü seçin — web sitesi, çoklu bağlantı sayfası, PDF, menü, vCard, WhatsApp, kupon, "
         "uygulama indirme ve daha fazlası — ve kodu tasarlayın.",
         "İndirip basın. Hedefi değiştirin ve taramaları panelden izleyin."],
        ["Ambalaj ve ürün etiketleri", "Afişler, broşürler ve açık hava reklamları",
         "Restoran masaları ve fişler", "Kartvizitler ve broşürler"],
        [("Statik ve dinamik QR kod arasındaki fark nedir?", "Statik kod içeriği desende "
          "saklar ve asla değişmez. Dinamik kod kısa bir bağlantı saklar; böylece hedefi "
          "değiştirebilir ve taramaları sayabilirsiniz."),
         ("Dinamik QR kodlarım çalışmayı durdurur mu?", "Hayır, kod hesabınızda aktif olduğu "
          "sürece çalışır. Ne zaman duraklatacağınıza veya bitiş tarihi koyacağınıza siz karar "
          "verirsiniz."),
         ("Dinamik QR kod oluşturucu ücretsiz mi?", "Evet. Beta süresince yayınlanan tüm "
          "özellikler adil kullanım sınırlarıyla ücretsizdir. Ücretli planlar önceden "
          "duyurulacak."),
         ("Ekibim kodları birlikte yönetebilir mi?", "Evet. Meslektaşlarınızı organizasyona "
          "davet edin ve her birine Sahip'ten İzleyici'ye kadar bir rol verin.")],
        "Dinamik QR kodlar", "Günlere göre taramaları gösteren Qrumy analiz paneli"),
    "digital-business-card": _p(
        "QR Kodlu Dijital Kartvizit – Qrumy Card",
        "QR kodlu dijital kartvizit oluşturun: fotoğraf, telefonlar, e-posta, web sitesi, "
        "harita, sosyal bağlantılar ve galeri. Tek dokunuşla kaydedilir. Betada ücretsiz.",
        "QR Kodlu Dijital Kartvizit",
        "Qrumy Card, bir kişi veya şirket için mobil iletişim sayfasıdır. Yaka kartı, masa "
        "veya kâğıt kartvizitteki tek bir QR kod onu açar; ziyaretçiler kişinizi tek "
        "dokunuşla telefonlarına kaydeder.",
        [("Tek dokunuşla kaydet", "Ziyaretçiler adınızı, telefonlarınızı, e-postanızı ve "
          "şirketinizi yazmadan rehberlerine ekler."),
         ("Her zaman güncel", "Unvanınızı, numaranızı veya fotoğrafınızı bir kez değiştirin — "
          "tüm basılı QR kodlar yeni bilgileri gösterir."),
         ("Sizin tarzınız", "Renginizde dört şablon (Classic, Modern, Bold, Minimal), "
          "fotoğraf veya logo ve kapak görseliyle."),
         ("Neyin işe yaradığını görün", "Her kart için günlük görüntülemeler, kaydedilen "
          "kişiler ve bağlantı tıklamaları.")],
        ["Altı adımlı düzenleyicide kişi veya şirket için kart oluşturun.",
         "İletişim bilgilerini, adres ve haritayı, sosyal bağlantıları ve 12'ye kadar galeri "
         "fotoğrafını ekleyin.",
         "Yayınlayın; QR kodu veya bağlantıyı kartvizitlerde, yaka kartlarında, e-posta "
         "imzalarında ve standınızda paylaşın."],
        ["Satış ekipleri ve yöneticiler", "Emlak ve sigorta danışmanları",
         "Serbest çalışanlar ve danışmanlar", "Fuarlar ve konferanslar"],
        [("Dijital kartvizit nedir?", "QR kod taranarak veya bağlantıya dokunularak açılan, "
          "iletişim bilgilerinizi içeren bir mobil web sayfasıdır — uygulama gerekmez."),
         ("vCard QR kodundan farkı nedir?", "vCard QR kodu sabit bilgileri desenin içinde "
          "saklar. Qrumy Card ise fotoğraf, sosyal bağlantılar, harita ve istatistiklerle "
          "istediğiniz zaman düzenleyebileceğiniz bir sayfadır."),
         ("Kişimi kaydetmek için uygulama gerekir mi?", "Hayır. Kart telefonun tarayıcısında "
          "açılır ve “Kişiyi kaydet” iPhone ve Android'de çalışır."),
         ("Tüm ekibim için kart oluşturabilir miyim?", "Evet. Aynı organizasyonda her "
          "meslektaş için kart veya bir şirket kartı oluşturun.")],
        "Dijital kartvizit", "Telefonda Qrumy Card dijital kartvizit"),
    "digital-menu": _p(
        "Restoran ve Kafeler için QR Menü – Dijital Menü | Qrumy",
        "Fotoğraf, fiyat, seçenek ve etiketlerle interaktif bir QR menü oluşturun. Yemekleri ve "
        "fiyatları yeniden basmadan güncelleyin. Beta süresince ücretsiz.",
        "Restoranlar için QR Kodlu Dijital Menü",
        "Misafirler masadaki kodu tarar ve fotoğraflı, hızlı bir mobil menüye göz atar. "
        "Yemekleri, fiyatları ve “tükendi” etiketlerini saniyeler içinde değiştirirsiniz — "
        "basılı QR kod aynı kalır.",
        [("Telefon için tasarlandı", "Kategoriler, arama, fotoğraflar ve üç görünüm: "
          "fotoğraflı liste, fotoğraf ızgarası veya kompakt."),
         ("Gerçek menü detayları", "Fiyat ve indirimli fiyat, boyutlar ve ekstralar; vegan, "
          "acı, glütensiz veya şefin seçimi gibi etiketler."),
         ("Markanız ve para biriminiz", "Logo, kapak görseli, renk ve para birimi (TRY, AZN, "
          "USD, EUR ve diğerleri)."),
         ("Mekân bilgisi aynı yerde", "Adres, telefon, çalışma saatleri ve misafirler için "
          "WiFi adı ve şifresi.")],
        ["Bir menü oluşturun; kategorileri ve yemekleri fotoğraf ve fiyatlarıyla ekleyin.",
         "Görünümü, rengi ve menü düğmelerinin dilini seçin.",
         "QR kodu masa kartlarına, kapıya veya fişlere basın — menüyü istediğiniz zaman "
         "düzenleyin."],
        ["Restoranlar ve kafeler", "Barlar ve kahve dükkânları", "Oteller ve oda servisi",
         "Yemek alanları ve paket servis broşürleri"],
        [("Bu bir PDF menü mü?", "Hayır. Arama, kategoriler ve fotoğraflarla interaktif bir "
          "mobil menüdür. İsterseniz Qrumy bir QR kodu PDF menüye de bağlayabilir."),
         ("Fiyatlar değişince QR kodu yeniden basmam gerekir mi?", "Hayır. Menüyü panelden "
          "düzenleyin; basılı kod her zaman en güncel sürümü açar."),
         ("Yemekleri tükendi olarak işaretleyebilir miyim?", "Evet. Bir ürünü bugün için "
          "tükendi olarak işaretleyin veya silmeden gizleyin."),
         ("Menü birden fazla dilde olabilir mi?", "Her menünün düğme ve etiketler için kendi "
          "dili vardır. Her dil için ayrı bir menü oluşturun.")],
        "Dijital menü", "Telefonda interaktif Qrumy dijital menüsü"),
    "qr-code-survey": _p(
        "QR Kod Anket ve Müşteri Geri Bildirimi | Qrumy",
        "QR kodlu anketlerle müşteri geri bildirimi toplayın. NPS, CSAT, CES, yıldız puanı ve "
        "14 soru türü; sonuçlar puanlarla anında gelir, CSV dışa aktarımı var.",
        "Müşteri Geri Bildirimi için QR Kodlu Anketler",
        "Kısa anketi deneyimin yaşandığı yere koyun — kasaya, masaya, odaya veya fişe. "
        "Müşteriler tarar ve saniyeler içinde yanıtlar; puanları ve yorumları geldikçe "
        "görürsünüz.",
        [("Hazır skorlar", "Net Tavsiye Skoru (NPS), müşteri memnuniyeti (CSAT) ve müşteri "
          "eforu (CES) sizin için hesaplanır."),
         ("14 soru türü", "Puan, yıldız, tek ve çoklu seçim, açılır liste, evet/hayır, kısa ve "
          "uzun metin, tarih ve iletişim bilgileri."),
         ("Tek anket, birçok kanal", "QR kod, doğrudan bağlantı veya web sitenize yerleştirme "
          "— logonuz ve renginizle."),
         ("Geri bildirime göre hareket edin", "Yanıtları meslektaşlarınıza atayın, etiketleyin, "
          "çözüldü olarak işaretleyin ve hepsini CSV'ye aktarın.")],
        ["Sıfırdan bir anket oluşturun veya bir NPS ya da memnuniyet sorusuyla başlayın.",
         "Yayınlayın ve QR kodu basın ya da bağlantıyı ve yerleştirme kodunu paylaşın.",
         "Sonuçları soru bazında izleyin, yorumları takip edin ve yanıtları dışa aktarın."],
        ["Restoranlar ve oteller", "Perakende mağazalar", "Klinikler ve hizmet noktaları",
         "Etkinlikler ve eğitimler"],
        [("QR kodlu anketler nasıl çalışır?", "Müşteriler kodu telefon kamerasıyla tarar ve "
          "anket tarayıcıda açılır — uygulama veya hesap gerekmez."),
         ("Geri bildirim anonim olabilir mi?", "Evet. İletişim bilgisi isteyip istemeyeceğinize "
          "siz karar verirsiniz: zorunlu, isteğe bağlı veya hiç."),
         ("NPS nedir?", "Net Tavsiye Skoru, kişilerin sizi tavsiye etme olasılığını 0–10 "
          "ölçeğinde sorar; Qrumy skoru otomatik hesaplar."),
         ("Anketi web siteme yerleştirebilir miyim?", "Evet. Her anketin bir QR kodu, "
          "doğrudan bağlantısı ve yerleştirme kodu vardır.")],
        "QR kodlu anketler", "Telefonda Qrumy müşteri geri bildirim anketi"),
    "event-lead-capture": _p(
        "Fuar ve Etkinliklerde QR Kodla Potansiyel Müşteri Toplama | Qrumy",
        "Fuar ve etkinliklerde QR kodla potansiyel müşteri toplayın: ziyaretçi kısa formu "
        "doldurur, siz nitelendirip CRM'e aktarırsınız. Beta süresince ücretsiz.",
        "Fuar ve Etkinliklerde Potansiyel Müşteri Toplama",
        "Ziyaretçiler standınızdaki QR kodu tarar ve kısa bir formda bilgilerini bırakır. "
        "Kaybolan kartvizitler ve fuar sonrası not yazmak yok — her potansiyel müşteri tek "
        "yerde, takibe hazır.",
        [("Toplama noktaları", "Her stand, katılımcı şirket veya satış temsilcisi için ayrı "
          "QR kod; her kaydın kaynağı bellidir."),
         ("Anında takip", "Her yeni kayıt için e-posta; katılımcılar kendi kayıtlarını görmek "
          "için özel bir bağlantı alır."),
         ("Yerinde nitelendirin", "Kayıtları sıcak, ılık veya soğuk olarak işaretleyin; yeni, "
          "iletişime geçildi, nitelikli ve kazanıldı aşamalarında ilerletin."),
         ("CRM'e aktarın", "Etkinlikten sonra tüm kayıtları ilgi alanları, notlar ve onayla "
          "birlikte CSV olarak indirin.")],
        ["Etkinliği oluşturun ve hangi alanları soracağınızı seçin: telefon, şirket, unvan, "
         "ilgi alanları, mesaj.",
         "Toplama noktaları ekleyin ve QR kodlarını stantlar, yaka kartları veya broşürler "
         "için basın.",
         "Kayıt listesinden görevlerle takip edin, ardından CRM'inize aktarın."],
        ["Fuar katılımcıları", "Konferans ve etkinlik organizatörleri", "B2B satış ekipleri",
         "Ürün lansmanları ve açık kapı günleri"],
        [("Ziyaretçilerin uygulamaya ihtiyacı var mı?", "Hayır. Telefon kamerasıyla tararlar, "
          "form tarayıcıda açılır."),
         ("Onay toplanıyor mu?", "Evet. Formda sizin metninizle zorunlu bir onay kutusu vardır "
          "ve onay her kayıtla saklanır."),
         ("Organizatör her katılımcıya kendi kayıtlarını verebilir mi?", "Evet. Her katılımcı "
          "için bir toplama noktası oluşturun ve özel kayıt sayfasını paylaşın."),
         ("Hangi CRM'ler destekleniyor?", "Kayıtlar CSV olarak dışa aktarılır; tüm büyük "
          "CRM'ler ve tablolar bunu içe alabilir.")],
        "Etkinlikte müşteri toplama", "Telefonda Qrumy etkinlik kayıt formu"),
    "qr-code-asset-management": _p(
        "QR Kod ile Demirbaş ve Varlık Takibi | Qrumy",
        "Ekipmanları QR etiketlerle takip edin: varlık profilleri, konumlar, bakım kayıtları, "
        "belgeler ve taramayla arıza bildirimi — uygulama gerekmez.",
        "QR Kod ile Varlık Yönetimi ve Arıza Bildirimi",
        "Her makineye, odaya ve cihaza bir QR etiket yapıştırın. Sorunu fark eden herkes "
        "tarar ve saniyeler içinde bildirir; ekibiniz her varlığın tüm geçmişini tek yerde "
        "görür.",
        [("QR ile arıza bildirimi", "Kategori, öncelik ve fotoğraf — sorumlular bilgilendirilir, "
          "acil bildirimler e-postayla."),
         ("Konumlar ve sorumluluk", "Bina, kat ve oda ağacı; her varlık için bir sorumlu kişi."),
         ("Bakım kaydı ve belgeler", "Servis kayıtları, kılavuzlar ve faturalar her varlıkta "
          "gizli tutulur."),
         ("Envanter dışa aktarımı", "Tüm varlık listesi kodlar, kategoriler ve konumlarla tek "
          "tıkla CSV'de.")],
        ["Varlıklarınızı kod, kategori, konum ve sorumlu kişiyle ekleyin.",
         "QR etiketleri basın ve ekipmanlara, odalara ve araçlara yapıştırın.",
         "Arıza bildirimlerini alın, bakımı kaydedin ve her varlığın geçmişini izleyin."],
        ["Tesis yönetimi", "Oteller ve ofisler", "Okullar ve üniversiteler",
         "Fabrikalar ve atölyeler"],
        [("Bildirim gönderenlerin hesaba veya uygulamaya ihtiyacı var mı?", "Hayır. Misafirler, "
          "öğrenciler veya personel etiketi tarar ve form tarayıcıda açılır."),
         ("Etiketi tarayan ne görür?", "Siz seçersiniz: temel bilgiler ve bildirim düğmesi olan "
          "herkese açık bir profil veya yalnızca bildirim formu."),
         ("Belgeler herkese açık mı?", "Hayır. Kılavuzlar, faturalar ve servis kayıtları "
          "yalnızca ekibinize özeldir."),
         ("Mevcut envanterimi ekleyebilir miyim?", "Varlık kodları otomatik oluşturulur veya "
          "kendi kodlarınızı kullanırsınız; tüm liste CSV'ye aktarılır.")],
        "QR varlık takibi", "Telefonda Qrumy ekipman arıza bildirim formu"),
    "multi-link-page": _p(
        "QR Kodlu Çoklu Bağlantı Sayfası – Link in Bio | Qrumy",
        "Tüm bağlantılarınızı QR kodlu tek bir mobil sayfada toplayın: Instagram, TikTok, "
        "WhatsApp, yemek siparişi, web sitesi ve daha fazlası. İstediğiniz zaman düzenleyin.",
        "QR Kodlu Çoklu Bağlantı Sayfası",
        "Tek bir QR kod tüm bağlantılarınızın olduğu sade bir mobil sayfa açar — sosyal "
        "profiller, WhatsApp, sipariş uygulamaları, rezervasyon ve web siteniz. Bağlantıları "
        "istediğiniz zaman değiştirin; basılı kod aynı kalır.",
        [("Tüm bağlantılar tek sayfada", "Sosyal profiller, mesajlaşma, sipariş ve rezervasyon "
          "uygulamaları, dosyalar ve web siteniz."),
         ("Tanıdık simgeler", "Instagram, TikTok, WhatsApp ve birçok platform için simgeler ve "
          "renkler, kendi düğme metinlerinizle."),
         ("Baskıdan sonra düzenleme", "Bağlantıları panelden ekleyin, kaldırın veya sıralayın "
          "— yeni QR kod gerekmez."),
         ("Tarama istatistikleri", "Sayfanızı kaç kişinin açtığını gün, cihaz ve ülkeye göre "
          "görün.")],
        ["Dinamik bir QR kod oluşturun ve “Çoklu bağlantı ve sosyal medya”yı seçin.",
         "Başlık, kısa açıklama ve bağlantılarınızı ekleyin.",
         "QR kodu kapınıza, ambalajınıza veya menünüze basın ya da bağlantıyı sosyal medya "
         "biyografinizde kullanın."],
        ["Kafeler, mağazalar ve salonlar", "İçerik üreticileri ve serbest çalışanlar",
         "Etkinlikler ve mekânlar", "Ambalaj ve broşürler"],
        [("Çoklu bağlantı sayfası nedir?", "Birkaç bağlantıyı listeleyen tek bir mobil "
          "sayfadır; genellikle “link in bio” sayfası denir. Tek QR kod veya bağlantı hepsini "
          "açar."),
         ("Instagram biyografi bağlantısı olarak kullanabilir miyim?", "Evet. Her sayfanın "
          "herhangi bir sosyal profile ekleyebileceğiniz kısa bağlantısı ve QR kodu vardır."),
         ("Bağlantıları sonra değiştirebilir miyim?", "Evet. Bu dinamik bir QR koddur, sayfayı "
          "istediğiniz zaman düzenleyebilirsiniz."),
         ("Dijital kartvizitten farkı nedir?", "Çoklu bağlantı sayfası bağlantılara odaklanır. "
          "Qrumy Card ise “Kişiyi kaydet”, fotoğraf, harita ve galeri içeren tam bir iletişim "
          "sayfasıdır.")],
        "Çoklu bağlantı sayfası", "Telefonda sosyal bağlantılı Qrumy çoklu bağlantı sayfası"),
    "event-qr-code": _p(
        "Etkinlik QR Kodu – Kayıt, Takvime Ekle ve Check-in | Qrumy",
        "Etkinlik QR kodu oluşturun: misafirler tek taramayla kayıt olur, etkinliği Google, "
        "Apple veya Outlook takvimine ekler, bilet ve hatırlatma alır. Betada ücretsiz.",
        "Kayıt ve Check-in Özellikli Etkinlik QR Kodu",
        "Tek tarama etkinlik sayfanızı açar: tarih, mekân, harita ve çevrim içi bağlantı. "
        "Misafirler kayıt olur, etkinliği takvimine ekler ve ekibinizin girişte taradığı QR "
        "kodlu bir bilet alır.",
        [("Tek taramayla kayıt", "Misafirler kendi telefonlarında ad ve e-postayla kayıt olur "
          "— uygulama gerekmez. Kontenjan belirleyin, dolunca kayıt kapanır."),
         ("Her takvime", "Google Takvim ve Outlook.com bağlantıları, Apple Takvim ve Outlook "
          "için .ics dosyası — doğru saat diliminde."),
         ("Bilet ve check-in", "Her misafir kişisel QR kodlu bir bilet alır. Ekibiniz onu "
          "telefon kamerasıyla tarar ve “Check-in” düğmesine dokunur."),
         ("Hatırlatma ve geri bildirim", "Bir gün önce otomatik e-posta hatırlatması, "
          "etkinlikten sonra da geri bildirim bağlantısı — örneğin bir Qrumy anketi.")],
        ["Dinamik bir QR kod oluşturun ve “Etkinlik” türünü seçin: ad, tarih, saat dilimi, "
         "mekân veya çevrim içi bağlantı.",
         "Kaydı açın, kontenjanı ve isterseniz geri bildirim bağlantısını ekleyin.",
         "Kodu davetiyelere, afişlere ve yaka kartlarına basın. Kayıtları ve check-in'leri QR "
         "kodun sayfasında izleyin ve CSV olarak indirin."],
        ["Buluşmalar, atölyeler ve konferanslar", "Restoran ve otel etkinlikleri",
         "Okul, üniversite ve topluluk etkinlikleri", "Ürün lansmanları ve açık kapı günleri"],
        [("Etkinlik QR kodu nedir?", "Tarih, yer ve ayrıntıların bulunduğu bir etkinlik "
          "sayfasını açan QR koddur. Misafirler orada kayıt olur, etkinliği takvime ekler ve "
          "bilet alır."),
         ("Misafirler etkinliği takvime ekleyebilir mi?", "Evet. Sayfada Google Takvim ve "
          "Outlook.com düğmeleri ile Apple Takvim, Outlook ve diğer takvimlerle çalışan bir "
          ".ics dosyası bulunur."),
         ("Check-in nasıl çalışır?", "Her misafir QR kodlu bir bilet bağlantısı alır. Qrumy'ye "
          "giriş yapmış bir ekip üyesi onu telefon kamerasıyla tarar ve “Check-in” düğmesine "
          "dokunur. Misafirleri paneldeki listeden de işaretleyebilirsiniz."),
         ("Kendi bilet sayfamı kullanabilir miyim?", "Evet. Harici bir kayıt bağlantısı "
          "ekleyin; sayfada Qrumy kaydı yerine “Kayıt ol” düğmesi görünür."),
         ("Statik bir sürümü var mı?", "Evet. Statik etkinlik QR kodu etkinliğin kendisini "
          "saklar ve telefon onu takvime eklemeyi önerir. Kayıt, bilet ve istatistik "
          "içermez.")],
        "Etkinlik QR kodu", "Telefonda kayıt ve takvime ekle düğmeleri olan Qrumy etkinlik "
        "sayfası"),
}
