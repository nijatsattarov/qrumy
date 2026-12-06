from . import page

TOOLS = {
    "qr-code-generator": page(
        "QR-Code-Generator – kostenlos, ohne Anmeldung | Qrumy",
        "Erstellen Sie QR-Codes für Links, WLAN, WhatsApp, Telefon, E-Mail, SMS, Standort oder "
        "Visitenkarte. Design wählen, Logo einfügen, PNG oder SVG gratis laden.",
        "QR-Code-Generator",
        "Wählen Sie, was der Code tun soll, füllen Sie ein, zwei Felder aus und laden Sie einen "
        "druckfertigen QR-Code herunter. Statische Codes sind dauerhaft kostenlos und "
        "funktionieren unabhängig von Qrumy.",
        ["Typ wählen: Website, WLAN, Text, Telefon, SMS, E-Mail, WhatsApp, Standort oder "
         "Visitenkarte.", "Felder ausfüllen – die Vorschau aktualisiert sich beim Tippen und "
         "wird automatisch testgescannt.", "Muster, Ecken, Farben, Rahmen und Logo wählen, "
         "dann PNG für Bildschirme oder SVG für den Druck herunterladen."],
        ["Plakate, Flyer und Schaufenster", "Restauranttische und Kassenbons",
         "Visitenkarten und E-Mail-Signaturen", "Verpackungen und Etiketten"],
        "Eine Bäckerei druckt einen QR-Code mit ihrem Instagram-Link auf die Papiertüten und "
        "einen WLAN-QR-Code auf jeden Tisch – Gäste verbinden sich, ohne nach dem Passwort zu "
        "fragen.",
        [("Ist dieser QR-Code-Generator wirklich kostenlos?", "Ja. Statische QR-Codes sind "
          "kostenlos – ohne Konto, Wasserzeichen oder Scan-Limit."),
         ("Laufen die Codes ab?", "Statische Codes laufen nie ab: Der Inhalt steckt im Muster "
          "selbst und hängt nicht von unseren Servern ab."),
         ("PNG oder SVG – was soll ich herunterladen?", "PNG (1024 px) eignet sich für Websites "
          "und Dokumente. SVG ist eine Vektordatei, die in jeder Größe scharf bleibt – ideal "
          "für den Druck."),
         ("Kann ich einen Code nach dem Druck ändern?", "Einen statischen nicht. Wenn sich der "
          "Link ändern kann oder Sie Scan-Statistiken möchten, erstellen Sie in Ihrem "
          "Qrumy-Konto einen kostenlosen dynamischen QR-Code.")],
        "QR-Code-Generator"),
    "url-qr-code-generator": page(
        "URL-QR-Code-Generator – Link als QR-Code, kostenlos | Qrumy",
        "Machen Sie aus jeder Webadresse einen QR-Code. Link wie example.com einfügen, Design "
        "wählen und PNG oder SVG kostenlos laden – ohne Registrierung.",
        "URL-QR-Code-Generator",
        "Fügen Sie eine Webadresse ein und erhalten Sie einen QR-Code, den jede Handykamera "
        "öffnet. Einfach „example.com“ tippen – https:// wird automatisch ergänzt.",
        ["Link zu Website, Speisekarte, Onlineshop, Formular oder Video einfügen.",
         "Vorschau prüfen – der Code wird vor dem Download testgescannt.",
         "PNG oder SVG herunterladen und vor dem Druck mit dem Handy testen."],
        ["Flyer mit Link zu Aktion oder Landingpage", "Online-Speisekarte oder Preisliste",
         "Buchungs- oder Anmeldeformular", "YouTube-Video oder Google-Drive-Datei"],
        "Ein Immobilienmakler setzt auf jedes „Zu verkaufen“-Schild einen URL-QR-Code mit "
        "Fotos und Preis genau dieser Wohnung.",
        [("Funktioniert der QR-Code noch, wenn sich meine Website ändert?", "Ein statischer "
          "URL-QR-Code öffnet immer genau die enthaltene Adresse. Zieht die Seite um, brauchen "
          "Sie einen neuen Code – oder einen dynamischen QR-Code, dessen Link Sie nach dem "
          "Druck ändern."),
         ("Kann ich lange Links mit UTM-Parametern nutzen?", "Ja, aber lange Links erzeugen "
          "dichtere Codes. Ein dynamischer Code hält das Muster klein und einfach."),
         ("Geht das mit Instagram- oder TikTok-Links?", "Ja, jeder https-Link funktioniert. "
          "Für mehrere Links auf einer Seite nutzen Sie eine Multi-Link-Seite in Qrumy.")],
        "URL-/Website-QR"),
    "wifi-qr-code-generator": page(
        "WLAN-QR-Code-Generator – WLAN-Passwort teilen | Qrumy",
        "Erstellen Sie einen WLAN-QR-Code: Gäste verbinden sich per Scan, ohne das Passwort "
        "einzutippen. Für iPhone und Android. Kostenlos als PNG und SVG.",
        "WLAN-QR-Code-Generator",
        "Netzwerkname und Passwort einmal eingeben. Gäste halten die Kamera auf den Code und "
        "sind verbunden – praktisch für Cafés, Büros, Hotels und zu Hause.",
        ["Netzwerknamen (SSID) genau so eingeben, wie er auf dem Handy erscheint.",
         "Verschlüsselung wählen (meist WPA/WPA2/WPA3) und Passwort eingeben.",
         "Code herunterladen und gut sichtbar platzieren – Tischaufsteller, Empfang oder "
         "Kühlschrank."],
        ["Cafés und Restaurants", "Hotelzimmer und Ferienwohnungen", "Besprechungsräume",
         "Gäste-WLAN zu Hause"],
        "Ein Café druckt Tischkarten „Gratis-WLAN – scan mich“. Das Team muss das Passwort "
        "nicht mehr dutzende Male am Tag buchstabieren.",
        [("Unterstützen iPhone und Android WLAN-QR-Codes?", "Ja. Die Kamera von iOS 11+ und "
          "aktuellen Android-Handys zeigt „Mit Netzwerk verbinden“ an."),
         ("Speichert Qrumy mein Passwort?", "Nein. Der kostenlose Generator speichert nichts: "
          "Die Netzwerkdaten stehen nur im heruntergeladenen QR-Code."),
         ("Was, wenn ich das WLAN-Passwort ändere?", "Erstellen Sie einen neuen Code mit dem "
          "neuen Passwort und ersetzen Sie den gedruckten."),
         ("Mein Netzwerk ist versteckt. Klappt das trotzdem?", "Ja – setzen Sie das Häkchen bei "
          "„Verstecktes Netzwerk“, damit Handys danach suchen.")],
        "WLAN-QR"),
    "email-qr-code-generator": page(
        "E-Mail-QR-Code-Generator – vorausgefüllte E-Mail | Qrumy",
        "Erstellen Sie einen QR-Code, der eine neue E-Mail mit Adresse, Betreff und Text "
        "öffnet. Kostenlos, ohne Anmeldung, als PNG und SVG.",
        "E-Mail-QR-Code-Generator",
        "Der Scan öffnet die Mail-App mit Ihrer Adresse – auf Wunsch mit Betreff und Text – "
        "bereit zum Senden.",
        ["E-Mail-Adresse eingeben, die die Nachrichten erhalten soll.",
         "Optional Betreff und kurzen Text vorausfüllen.",
         "Code herunterladen und mit der Mail-App Ihres Handys testen."],
        ["Kundenservice und Reklamationen", "Angebots- oder Katalog-Anfrage",
         "Zu- und Absagen sowie Anmeldungen", "Feedback auf dem Produktetikett"],
        "Ein Möbelhaus setzt auf die Preisschilder im Showroom einen E-Mail-QR-Code „Angebot "
        "anfragen“ – der Produktname steht schon im Betreff.",
        [("Welche Apps öffnen die E-Mail?", "Die Standard-Mail-App des Handys – Gmail, "
          "Outlook, Apple Mail und andere."),
         ("Wird die E-Mail automatisch gesendet?", "Nein. Die Nachricht wird nur vorbereitet; "
          "die Person prüft sie und tippt auf Senden."),
         ("Kann ich Antworten stattdessen in einem Formular sammeln?", "Ja – Qrumy Umfragen "
          "bietet ein mobiles Formular mit allen Antworten an einem Ort, ausgewertet und "
          "exportierbar.")],
        "E-Mail-QR"),
    "phone-qr-code-generator": page(
        "Telefonnummer-QR-Code – Anruf per Scan | Qrumy",
        "Erstellen Sie einen QR-Code, der einen Anruf bei Ihrer Nummer startet. Ideal für "
        "Schilder, Fahrzeuge und Flyer. Kostenlos, ohne Anmeldung, PNG und SVG.",
        "Telefonnummer-QR-Code-Generator",
        "Der Scan bietet an, Ihre Nummer anzurufen – kein Tippen, keine Zahlendreher.",
        ["Nummer mit Ländervorwahl eingeben, z. B. +49 151 23456789.",
         "Vorschau prüfen und ein Design in Ihren Markenfarben wählen.",
         "Code herunterladen und einen kurzen Hinweis wie „Scannen zum Anrufen“ ergänzen."],
        ["Lieferwagen und Taxis", "„Zu vermieten“- und „Zu verkaufen“-Schilder",
         "Notfall- und Servicekontakte", "Flyer lokaler Dienstleister"],
        "Ein Installateur klebt einen Telefon-QR-Code auf seinen Transporter: Autofahrer im "
        "Stau speichern die Nummer per Scan, statt sie abzulesen.",
        [("Wird automatisch angerufen?", "Nein. Das Handy zeigt die Nummer und die Person "
          "entscheidet, ob sie anruft."),
         ("Soll ich die Ländervorwahl angeben?", "Ja, dann funktioniert der Code auch für "
          "Besucher und im Roaming."),
         ("Können Leute meine Daten speichern?", "Nutzen Sie den vCard-QR-Code oder eine Qrumy "
          "Card – sie speichern Name, Telefon und E-Mail als Kontakt.")],
        "Telefon-QR"),
    "whatsapp-qr-code-generator": page(
        "WhatsApp-QR-Code-Generator – Chat sofort starten | Qrumy",
        "Erstellen Sie einen WhatsApp-QR-Code, der einen Chat mit Ihrer Nummer und optionaler "
        "Nachricht öffnet. Kostenlos, ohne Anmeldung, als PNG oder SVG.",
        "WhatsApp-QR-Code-Generator",
        "Kunden scannen und landen im WhatsApp-Chat mit Ihnen – die Nachricht kann schon "
        "sagen, was sie möchten, z. B. „Ich möchte bestellen“.",
        ["WhatsApp-Nummer mit Ländervorwahl eingeben.",
         "Optional die erste Nachricht schreiben, die Kunden Ihnen senden.",
         "Code herunterladen und auf Speisekarten, Verpackungen oder die Ladentür setzen."],
        ["Bestellungen und Reservierungen", "Kundenservice", "Preisfragen im Laden",
         "Service nach dem Kauf"],
        "Ein Blumenladen druckt auf Visitenkarten und Tüten einen WhatsApp-QR-Code mit der "
        "Nachricht „Ich möchte einen Strauß bestellen“.",
        [("Funktioniert das mit WhatsApp Business?", "Ja, mit WhatsApp- und WhatsApp-Business-"
          "Nummern."),
         ("Sehen Leute meine Nummer?", "Ja – der Chat öffnet sich mit Ihrer Nummer, wie bei "
          "jedem WhatsApp-Kontakt."),
         ("Kann ich die vorausgefüllte Nachricht später ändern?", "Bei einem statischen Code "
          "nicht. Mit einem dynamischen QR-Code ändern Sie Nachricht oder Nummer nach dem "
          "Druck.")],
        "WhatsApp-QR"),
    "sms-qr-code-generator": page(
        "SMS-QR-Code-Generator – vorgeschriebene SMS | Qrumy",
        "Erstellen Sie einen QR-Code, der eine SMS an Ihre Nummer mit fertigem Text öffnet. "
        "Ideal für Anmeldungen und schnelle Antworten. Kostenlos als PNG/SVG.",
        "SMS-QR-Code-Generator",
        "Der Code öffnet die Nachrichten-App mit Ihrer Nummer und fertigem Text – nützlich, "
        "wenn jemand kein WhatsApp oder mobiles Internet hat.",
        ["Telefonnummer eingeben, die die Nachrichten empfängt.",
         "Nachricht schreiben, z. B. ein Stichwort wie „INFO“ oder „TISCH FÜR 2“.",
         "Code herunterladen und vor dem Druck testen."],
        ["Stichwort-Kampagnen und Anmeldungen", "Schnelle Buchungen",
         "Abstimmungen und Gewinnspiele", "Serviceanfragen bei schwachem Internet"],
        "Eine Autowerkstatt klebt einen SMS-QR-Code auf die Windschutzscheibe: „ERINNERN“ "
        "bucht die Erinnerung an den nächsten Ölwechsel.",
        [("Kostet das Senden Geld?", "Der Absender zahlt seinen normalen SMS-Tarif; der "
          "QR-Code selbst ist kostenlos."),
         ("Wird die SMS automatisch gesendet?", "Nein, die Person sieht die Nachricht und "
          "tippt auf Senden."),
         ("Sehe ich, wie viele gescannt haben?", "Statische Codes lassen sich nicht zählen. "
          "Ein dynamischer QR-Code in Qrumy zeigt jeden Scan nach Tag, Gerät und Land.")],
        "SMS-QR"),
    "vcard-qr-code-generator": page(
        "vCard-QR-Code-Generator – Kontaktdaten speichern | Qrumy",
        "Erstellen Sie einen vCard-QR-Code für Ihre Visitenkarte. Ein Scan speichert Name, "
        "Telefon, E-Mail, Firma und Website im Adressbuch. Kostenlos.",
        "vCard-QR-Code-Generator",
        "Ein vCard-QR-Code enthält eine vollständige Kontaktkarte. Scannen, auf „Speichern“ "
        "tippen – kein Abtippen von Namen und Nummern mehr.",
        ["Name, Firma, Position, Telefon, E-Mail und Website ausfüllen.",
         "Kurz halten: Weniger Zeichen ergeben einen saubereren, kleineren Code.",
         "SVG herunterladen und mit dem Visitenkarten-Layout an die Druckerei geben."],
        ["Gedruckte Visitenkarten", "Konferenz-Namensschilder und Messestände",
         "E-Mail-Signaturen und Lebensläufe", "Empfang und Türschilder"],
        "Eine Vertriebsleiterin druckt einen vCard-QR-Code auf die Rückseite ihrer Karte; nach "
        "der Messe sind Kontakte in Sekunden gespeichert, statt sich auf dem Schreibtisch zu "
        "stapeln.",
        [("Was ist eine vCard?", "Ein Standardformat für Kontaktdateien, das iPhone, Android "
          "und Outlook als Kontakt speichern."),
         ("Warum ist mein vCard-Code so dicht?", "Er enthält alle Ihre Daten. Lassen Sie "
          "optionale Felder weg oder nutzen Sie eine Qrumy Card: Der QR bleibt klein und die "
          "Seite bietet Platz für Fotos, Social-Links und mehr."),
         ("Kann ich meine Daten später ändern?", "Eine statische vCard nicht. Eine Qrumy Card "
          "(digitale Visitenkarte) lässt sich jederzeit ohne Neudruck bearbeiten.")],
        "vCard-/Kontakt-QR"),
    "location-qr-code-generator": page(
        "Standort-QR-Code-Generator – Google Maps öffnen | Qrumy",
        "Erstellen Sie einen QR-Code, der Ihren Standort mit Route auf der Karte öffnet. "
        "Koordinaten eingeben, gestalten und PNG oder SVG gratis laden.",
        "Standort-QR-Code-Generator",
        "Der Code öffnet eine Kartenmarkierung genau an Ihrem Standort – Besucher erhalten die "
        "Route mit einem Scan.",
        ["Ort in Google Maps suchen, Markierung lange drücken und Koordinaten kopieren.",
         "Breiten- und Längengrad einfügen, optional einen Ortsnamen.",
         "Code für Einladungen, Flyer oder Eingangsschilder herunterladen."],
        ["Event- und Hochzeitseinladungen", "Schwer zu findende Eingänge und Lager",
         "Anfahrt zu Hotel oder Ferienwohnung", "Liefer- und Abholpunkte"],
        "Eine Hochzeitseinladung enthält einen Standort-QR-Code, der das Restaurant auf der "
        "Karte öffnet – niemand muss suchen.",
        [("Wie finde ich meine Koordinaten?", "In Google Maps die Stelle gedrückt halten; die "
          "Koordinaten erscheinen oben oder in der Suchleiste."),
         ("Welche Karten-App öffnet sich?", "Auf den meisten Handys Google Maps; iPhones fragen "
          "eventuell, welche App genutzt werden soll."),
         ("Kann ich auch Adresse und Telefon hinzufügen?", "Für eine komplette Kontaktseite mit "
          "Adresse, Karte, Telefon und Öffnungszeiten nutzen Sie eine Qrumy Card.")],
        "Standort-QR"),
    "text-qr-code-generator": page(
        "Text-QR-Code-Generator – reiner Text als QR | Qrumy",
        "Machen Sie aus kurzem Text einen QR-Code, der auf jedem Handy angezeigt wird – zum "
        "Lesen ist kein Internet nötig. Kostenlos, ohne Anmeldung, PNG und SVG.",
        "Text-QR-Code-Generator",
        "Der Text steckt im Code selbst und lässt sich daher auch ohne Internetverbindung "
        "lesen.",
        ["Text eingeben oder einfügen – bis etwa 300 Zeichen bleibt der Code gut scannbar.",
         "Vorschau prüfen; lange Texte erzeugen dichtere Codes.",
         "Herunterladen und drucken. Vor großen Auflagen mit zwei Handys testen."],
        ["Seriennummern und Lageretiketten", "Kurze Anleitungen an Geräten",
         "Schnitzeljagden und Spiele", "Botschaften auf Geschenken und Einladungen"],
        "Ein Lager beschriftet Regale mit Text-QR-Codes, die den Lagerplatz enthalten – das "
        "Team scannt sie offline.",
        [("Wie lang darf der Text sein?", "Technisch über tausend Zeichen, aber kurze Texte "
          "ergeben kleine Codes, die sich leicht scannen lassen."),
         ("Braucht man zum Lesen Internet?", "Nein, das Handy liest ihn direkt aus dem Bild."),
         ("Kann ich den Text formatieren?", "Nein, es ist reiner Text. Für eine gestaltete "
          "Seite mit Bildern und Links nutzen Sie einen dynamischen QR-Code mit Landingpage.")],
        "Text-QR"),
}
