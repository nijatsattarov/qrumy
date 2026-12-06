from . import page

TOOLS = {
    "qr-code-generator": page(
        "QR Kod Oluşturucu – Ücretsiz, Kayıt Gerektirmez | Qrumy",
        "Bağlantı, WiFi, WhatsApp, telefon, e-posta, SMS, konum veya kartvizit için QR kod "
        "oluşturun. Tasarım seçin, logo ekleyin, PNG veya SVG olarak ücretsiz indirin.",
        "QR Kod Oluşturucu",
        "Kodun ne yapacağını seçin, bir iki alanı doldurun ve baskıya hazır QR kodu indirin. "
        "Statik kodlar sonsuza kadar ücretsizdir ve Qrumy'den bağımsız çalışır.",
        ["Türü seçin: web sitesi, WiFi, metin, telefon, SMS, e-posta, WhatsApp, konum veya "
         "kartvizit.", "Alanları doldurun — önizleme siz yazdıkça güncellenir ve otomatik "
         "test taramasından geçer.", "Desen, köşe stili, renkler, çerçeve ve logo seçin; "
         "ekran için PNG, baskı için SVG indirin."],
        ["Afişler, broşürler ve vitrinler", "Restoran masaları ve fişler",
         "Kartvizitler ve e-posta imzaları", "Ürün ambalajları ve etiketler"],
        "Bir fırın kâğıt poşetlerine Instagram bağlantılı QR kod, her masaya da WiFi QR kodu "
        "basıyor; misafirler şifre sormadan bağlanıyor.",
        [("Bu QR kod oluşturucu gerçekten ücretsiz mi?", "Evet. Statik QR kodlar hesap, filigran "
          "ve tarama sınırı olmadan ücretsizdir."),
         ("Kodların süresi doluyor mu?", "Statik kodların süresi dolmaz: içerik desenin "
          "kendisinde saklanır ve sunucularımıza bağlı değildir."),
         ("PNG mi SVG mi indirmeliyim?", "PNG (1024 px) web siteleri ve belgeler için idealdir. "
          "SVG her boyutta keskin kalan vektör dosyadır; baskı için en iyisidir."),
         ("Baskıdan sonra kodu değiştirebilir miyim?", "Statik kodu değiştiremezsiniz. Bağlantı "
          "değişebilecekse veya tarama istatistiği istiyorsanız Qrumy hesabınızda ücretsiz "
          "dinamik QR kod oluşturun.")],
        "QR kod oluşturucu"),
    "url-qr-code-generator": page(
        "URL QR Kod Oluşturucu – Web Sitesi için Ücretsiz QR | Qrumy",
        "Herhangi bir web adresini QR koda dönüştürün. example.com gibi bir bağlantı "
        "yapıştırın, tasarlayın ve PNG veya SVG olarak ücretsiz indirin — kayıt gerekmez.",
        "URL QR Kod Oluşturucu",
        "Web sitesi adresini yapıştırın ve her telefon kamerasıyla açılan bir QR kod alın. "
        "Sadece “example.com” yazmanız yeterli — https:// otomatik eklenir.",
        ["Web sitenizin, menünüzün, online mağazanızın, formunuzun veya videonuzun bağlantısını "
         "yapıştırın.", "Önizlemeyi kontrol edin — kod indirilmeden önce test taramasından "
         "geçer.", "PNG veya SVG indirin ve baskıdan önce telefonunuzla deneyin."],
        ["Broşürden kampanya sayfasına geçiş", "Online menü veya fiyat listesi",
         "Rezervasyon veya kayıt formu", "YouTube videosu veya Google Drive dosyası"],
        "Bir emlak danışmanı her “Satılık” tabelasına o dairenin fotoğraflarını ve fiyatını "
        "gösteren URL QR kodu koyuyor.",
        [("Web sitem değişirse QR kod çalışır mı?", "Statik URL QR kod her zaman içindeki "
          "adresi açar. Sayfa taşınırsa yeni kod gerekir — ya da bağlantısını baskıdan sonra "
          "değiştirebileceğiniz dinamik QR kod kullanın."),
         ("UTM parametreli uzun bağlantılar kullanabilir miyim?", "Evet, ama uzun bağlantılar "
          "kodu sıklaştırır. Dinamik kod deseni küçük ve sade tutar."),
         ("Instagram veya TikTok bağlantılarıyla çalışır mı?", "Evet, her https bağlantısı "
          "çalışır. Tek sayfada birden çok bağlantı için Qrumy'de çoklu bağlantı sayfası "
          "kullanın.")],
        "URL / web sitesi QR"),
    "wifi-qr-code-generator": page(
        "WiFi QR Kod Oluşturucu – WiFi Şifresini Paylaşın | Qrumy",
        "Misafirlerin şifre yazmadan tarayarak ağınıza bağlanması için WiFi QR kodu oluşturun. "
        "iPhone ve Android'de çalışır. Ücretsiz PNG ve SVG indirme.",
        "WiFi QR Kod Oluşturucu",
        "Ağ adını ve şifreyi bir kez girin. Misafirler kamerayı koda tutar ve bağlanır — "
        "kafeler, ofisler, oteller ve evler için pratik.",
        ["Ağ adını (SSID) telefonunuzda göründüğü gibi yazın.",
         "Güvenlik türünü seçin (genellikle WPA/WPA2/WPA3) ve şifreyi girin.",
         "Kodu indirip misafirlerin görebileceği yere koyun — masa kartı, resepsiyon veya "
         "buzdolabı."],
        ["Kafeler ve restoranlar", "Otel odaları ve pansiyonlar", "Ofis toplantı odaları",
         "Evdeki misafir ağı"],
        "Bir kafe “Ücretsiz WiFi — beni tarayın” masa kartları basıyor. Çalışanlar artık günde "
        "onlarca kez şifreyi hecelemiyor.",
        [("iPhone ve Android WiFi QR kodlarını destekliyor mu?", "Evet. iOS 11+ ve güncel Android "
          "telefonların kamerası “Ağa katıl” bildirimi gösterir."),
         ("Şifremi Qrumy saklıyor mu?", "Hayır. Ücretsiz oluşturucu hiçbir şey kaydetmez: ağ "
          "bilgileri yalnızca indirdiğiniz QR kodun içindedir."),
         ("WiFi şifresini değiştirirsem ne olur?", "Yeni şifreyle yeni bir kod oluşturun ve "
          "basılı olanı değiştirin."),
         ("Ağım gizli. Yine de çalışır mı?", "Evet — telefonların ağı araması için “Gizli ağ” "
          "seçeneğini işaretleyin.")],
        "WiFi QR"),
    "email-qr-code-generator": page(
        "E-posta QR Kod Oluşturucu – Hazır E-posta | Qrumy",
        "Adresi, konusu ve mesajı önceden doldurulmuş yeni bir e-posta açan QR kod oluşturun. "
        "Ücretsiz, kayıt yok, PNG ve SVG indirme.",
        "E-posta QR Kod Oluşturucu",
        "Kodu taramak telefonun e-posta uygulamasını adresinizle — isterseniz konu ve mesajla "
        "— gönderilmeye hazır şekilde açar.",
        ["Mesajları alacak e-posta adresini girin.",
         "İsterseniz bir konu ve kısa bir hazır mesaj ekleyin.",
         "Kodu indirin ve telefonunuzun e-posta uygulamasıyla deneyin."],
        ["Müşteri desteği ve şikâyetler", "Fiyat teklifi veya katalog talebi",
         "Etkinlik katılım bildirimi ve kayıt", "Ürün etiketinde geri bildirim"],
        "Bir mobilya mağazası, showroom fiyat etiketlerine konu satırında ürün adı yazılı "
        "“Teklif isteyin” e-posta QR kodu ekliyor.",
        [("E-postayı hangi uygulamalar açar?", "Telefonun varsayılan e-posta uygulaması — "
          "Gmail, Outlook, Apple Mail ve diğerleri."),
         ("E-posta otomatik gönderilir mi?", "Hayır. Mesaj yalnızca hazırlanır; kişi kontrol "
          "edip Gönder'e dokunur."),
         ("Yanıtları bir formda toplayabilir miyim?", "Evet — Qrumy Anketler, yanıtları tek "
          "yerde toplayan, puanlayan ve dışa aktarılabilen bir mobil form sunar.")],
        "E-posta QR"),
    "phone-qr-code-generator": page(
        "Telefon Numarası QR Kod Oluşturucu – Tarayınca Arasın | Qrumy",
        "Numaranızı arayan bir QR kod oluşturun. Tabelalar, araçlar ve broşürler için ideal. "
        "Ücretsiz, kayıt yok, PNG ve SVG indirme.",
        "Telefon Numarası QR Kod Oluşturucu",
        "Kişiler kodu tarar ve telefonları numaranızı aramayı önerir — yazmak yok, yanlış "
        "rakam yok.",
        ["Numarayı ülke koduyla girin, ör. +90 532 123 45 67.",
         "Önizlemeyi kontrol edin ve markanıza uygun bir tasarım seçin.",
         "Kodu indirin ve “Aramak için tarayın” gibi kısa bir çağrı ekleyin."],
        ["Teslimat araçları ve taksiler", "“Kiralık” ve “Satılık” tabelaları",
         "Acil durum ve servis iletişimi", "Yerel hizmet broşürleri"],
        "Bir tesisatçı minibüsüne telefon QR kodu koyuyor: trafikte bekleyen sürücüler numarayı "
        "okumaya çalışmak yerine tarayarak kaydediyor.",
        [("Otomatik arar mı?", "Hayır. Telefon numarayı gösterir, aramaya kişi karar verir."),
         ("Ülke kodunu eklemeli miyim?", "Evet, böylece kod turistlerde ve dolaşımdaki "
          "telefonlarda da çalışır."),
         ("Kişiler bilgilerimi kaydedebilir mi?", "vCard QR kodu veya Qrumy Card kullanın — "
          "adınızı, telefonunuzu ve e-postanızı kişi olarak kaydeder.")],
        "Telefon QR"),
    "whatsapp-qr-code-generator": page(
        "WhatsApp QR Kod Oluşturucu – Anında Sohbet Başlatın | Qrumy",
        "Numaranızla sohbet açan, isteğe bağlı hazır mesajlı WhatsApp QR kodu oluşturun. "
        "Ücretsiz, kayıt yok, PNG veya SVG indirin.",
        "WhatsApp QR Kod Oluşturucu",
        "Müşteriler tarar ve sizinle WhatsApp sohbetine düşer — mesaj ne istediklerini zaten "
        "söyleyebilir, ör. “Sipariş vermek istiyorum”.",
        ["WhatsApp numaranızı ülke koduyla girin.",
         "İsterseniz müşterilerin size göndereceği ilk mesajı yazın.",
         "Kodu indirin ve menülere, ambalajlara veya mağaza kapınıza koyun."],
        ["Siparişler ve rezervasyonlar", "Müşteri desteği", "Mağazada fiyat soruları",
         "Satış sonrası hizmet"],
        "Bir çiçekçi kartvizitlerine ve poşetlerine “Buket sipariş etmek istiyorum” mesajlı "
        "WhatsApp QR kodu basıyor.",
        [("WhatsApp Business ile çalışır mı?", "Evet, hem WhatsApp hem WhatsApp Business "
          "numaralarıyla çalışır."),
         ("Kişiler numaramı görür mü?", "Evet — sohbet, her WhatsApp kişisinde olduğu gibi "
          "numaranızla açılır."),
         ("Hazır mesajı sonra değiştirebilir miyim?", "Statik kodda değiştiremezsiniz. Dinamik "
          "QR kod, mesajı veya numarayı baskıdan sonra düzenlemenizi sağlar.")],
        "WhatsApp QR"),
    "sms-qr-code-generator": page(
        "SMS QR Kod Oluşturucu – Hazır Kısa Mesaj | Qrumy",
        "Metni önceden yazılmış bir SMS'i numaranıza açan QR kod oluşturun. Abonelik ve hızlı "
        "yanıtlar için ideal. Ücretsiz PNG/SVG.",
        "SMS QR Kod Oluşturucu",
        "Kod, mesajlaşma uygulamasını numaranız ve hazır mesajla açar — kişilerde WhatsApp veya "
        "mobil veri olmadığında işe yarar.",
        ["Mesajları alacak telefon numarasını girin.",
         "Mesajı yazın, ör. “BİLGİ” veya “2 KİŞİ REZERVASYON” gibi bir anahtar kelime.",
         "Kodu indirin ve baskıdan önce deneyin."],
        ["Anahtar kelime kampanyaları ve abonelikler", "Hızlı rezervasyonlar",
         "Oylamalar ve yarışmalar", "İnternetin zayıf olduğu yerlerde servis talepleri"],
        "Bir oto servis cam etiketlerine SMS QR kodu koyuyor: “HATIRLAT” mesajı bir sonraki yağ "
        "değişimi için hatırlatma oluşturuyor.",
        [("Gönderim ücretli mi?", "Gönderen normal SMS ücretini öder; QR kodun kendisi "
          "ücretsizdir."),
         ("SMS otomatik gönderilir mi?", "Hayır, kişi mesajı görür ve Gönder'e dokunur."),
         ("Kaç kişinin taradığını görebilir miyim?", "Statik kodlar sayılamaz. Qrumy'deki "
          "dinamik QR kod her taramayı gün, cihaz ve ülkeye göre gösterir.")],
        "SMS QR"),
    "vcard-qr-code-generator": page(
        "vCard QR Kod Oluşturucu – Kişi Bilgilerini Kaydedin | Qrumy",
        "Kartvizitiniz için vCard QR kodu oluşturun. Tek tarama adınızı, telefonunuzu, "
        "e-postanızı, şirketinizi ve web sitenizi rehbere kaydeder. Ücretsiz.",
        "vCard QR Kod Oluşturucu",
        "vCard QR kodu eksiksiz bir kişi kartı taşır. Kişiler tarar ve “Kaydet”e dokunur — "
        "kâğıt kartvizitlerden isim ve numara yazmaya son.",
        ["Adınızı, şirketinizi, unvanınızı, telefonunuzu, e-postanızı ve web sitenizi "
         "doldurun.", "Bilgileri kısa tutun: daha az karakter daha temiz ve küçük bir kod "
         "demektir.", "SVG indirin ve kartvizit tasarımınızla birlikte matbaaya verin."],
        ["Basılı kartvizitler", "Konferans yaka kartları ve standlar",
         "E-posta imzaları ve özgeçmişler", "Resepsiyonlar ve kapı tabelaları"],
        "Bir satış müdürü kartvizitinin arkasına vCard QR kodu basıyor; fuardan sonra kişiler "
        "masada birikmek yerine saniyeler içinde kaydediliyor.",
        [("vCard nedir?", "iPhone, Android ve Outlook'un kişi olarak kaydedebildiği standart "
          "bir kişi dosyası biçimidir."),
         ("vCard kodum neden bu kadar sık?", "Tüm bilgilerinizi taşır. İsteğe bağlı alanları "
          "çıkarın veya Qrumy Card kullanın: QR küçük kalır, sayfa ise fotoğraf, sosyal "
          "bağlantılar ve daha fazlasını barındırır."),
         ("Bilgilerimi sonra güncelleyebilir miyim?", "Statik vCard değişmez. Qrumy Card "
          "(dijital kartvizit) yeniden basmadan istediğiniz zaman düzenlenebilir.")],
        "vCard / kişi QR"),
    "location-qr-code-generator": page(
        "Konum QR Kod Oluşturucu – Google Haritalar'da Açın | Qrumy",
        "Konumunuzu haritada yol tarifiyle açan bir QR kod oluşturun. Koordinatları girin, "
        "tasarlayın ve PNG veya SVG olarak ücretsiz indirin.",
        "Konum QR Kod Oluşturucu",
        "Kod tam konumunuzda bir harita iğnesi açar; ziyaretçiler tek taramayla yol tarifi "
        "alır.",
        ["Google Haritalar'da yerinizi bulun, iğneye uzun basın ve koordinatları kopyalayın.",
         "Enlem ve boylamı, isterseniz bir yer adıyla birlikte yapıştırın.",
         "Kodu davetiyeler, broşürler veya giriş tabelaları için indirin."],
        ["Etkinlik ve düğün davetiyeleri", "Bulunması zor girişler ve depolar",
         "Otel ve daire yol tarifleri", "Teslimat ve teslim alma noktaları"],
        "Bir düğün davetiyesinde restoranı haritada açan konum QR kodu var — misafirler yeri "
        "aramak zorunda kalmıyor.",
        [("Koordinatlarımı nasıl bulurum?", "Google Haritalar'da noktaya basılı tutun; "
          "koordinatlar üstte veya arama çubuğunda görünür."),
         ("Hangi harita uygulaması açılır?", "Çoğu telefonda Google Haritalar; iPhone hangi "
          "uygulamayı kullanacağınızı sorabilir."),
         ("Adres ve telefon da ekleyebilir miyim?", "Adres, harita, telefon ve çalışma "
          "saatlerinin olduğu tam bir iletişim sayfası için Qrumy Card kullanın.")],
        "Konum QR"),
    "text-qr-code-generator": page(
        "Metin QR Kod Oluşturucu – Düz Metin QR | Qrumy",
        "Kısa bir metni her telefonda gösteren QR koda dönüştürün — okumak için internet "
        "gerekmez. Ücretsiz, kayıt yok, PNG ve SVG indirme.",
        "Metin QR Kod Oluşturucu",
        "Metin kodun içinde saklanır, bu yüzden internet bağlantısı olmadan da okunabilir.",
        ["Metninizi yazın veya yapıştırın — yaklaşık 300 karaktere kadar kod kolay taranır.",
         "Önizlemeyi kontrol edin; uzun metinler daha sık kod oluşturur.",
         "İndirin ve basın. Büyük baskıdan önce iki telefonla deneyin."],
        ["Seri numaraları ve depo etiketleri", "Ekipman üzerindeki kısa talimatlar",
         "Hazine avı ve oyunlar", "Hediye ve davetiyelerdeki mesajlar"],
        "Bir depo raflarını yer kodunu içeren metin QR kodlarıyla etiketliyor; çalışanlar "
        "bunları internetsiz tarıyor.",
        [("Metin ne kadar uzun olabilir?", "Teknik olarak binden fazla karakter, ama kısa "
          "metinler kolay taranan küçük kodlar oluşturur."),
         ("Metni okumak için internet gerekir mi?", "Hayır, telefon onu doğrudan görüntüden "
          "çözer."),
         ("Metni biçimlendirebilir miyim?", "Hayır, düz metindir. Görsel ve bağlantılı bir "
          "sayfa için sayfalı dinamik QR kod kullanın.")],
        "Metin QR"),
}
