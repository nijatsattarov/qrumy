from . import product as _p

PRODUCTS = {
    "dynamic-qr-code-generator": _p(
        "Dynamischer QR-Code-Generator – änderbar mit Statistik | Qrumy",
        "Erstellen Sie dynamische QR-Codes, die Sie nach dem Druck ändern. Link jederzeit "
        "anpassen, Scans nach Tag, Gerät und Land sehen. Kostenlos während der Beta.",
        "Dynamischer QR-Code-Generator",
        "Ein dynamischer QR-Code öffnet einen kurzen Qrumy-Link, den Sie steuern. Einmal "
        "drucken, dann das Ziel ändern, pausieren oder sehen, wer scannt – ohne Neudruck.",
        [("Nach dem Druck ändern", "Leiten Sie denselben gedruckten Code jederzeit auf eine "
          "neue Seite, Datei oder Aktion."),
         ("Scan-Statistiken", "Scans nach Tag, Gerät, Betriebssystem, Browser, Land, Stadt und "
          "Kampagne (UTM), mit CSV-Export."),
         ("Jeder Code unter Kontrolle", "Code pausieren, Ablaufdatum oder Scan-Limit setzen, "
          "Codes in Ordnern mit Tags sortieren."),
         ("Für große Mengen", "Hunderte Codes aus einer CSV-Datei erstellen und als PNG oder "
          "SVG mit Farben, Logo und Rahmen laden.")],
        ["Kostenloses Qrumy-Konto mit E-Mail oder Google anlegen.",
         "Typ wählen – Website, Multi-Link-Seite, PDF, Speisekarte, vCard, WhatsApp, Gutschein, "
         "App-Download und mehr – und den Code gestalten.",
         "Herunterladen und drucken. Ziel ändern und Scans im Dashboard verfolgen."],
        ["Verpackungen und Produktetiketten", "Plakate, Flyer und Außenwerbung",
         "Restauranttische und Kassenbons", "Visitenkarten und Broschüren"],
        [("Was ist der Unterschied zwischen statischem und dynamischem QR-Code?", "Ein "
          "statischer Code speichert den Inhalt im Muster und ändert sich nie. Ein dynamischer "
          "speichert einen Kurzlink – so ändern Sie das Ziel und zählen Scans."),
         ("Hören meine dynamischen QR-Codes auf zu funktionieren?", "Nein, solange der Code in "
          "Ihrem Konto aktiv ist. Sie entscheiden, wann Sie ihn pausieren oder ablaufen lassen."),
         ("Ist der dynamische QR-Code-Generator kostenlos?", "Ja. Während der Beta sind alle "
          "veröffentlichten Funktionen mit Fair-Use-Limits kostenlos. Bezahltarife kündigen wir "
          "rechtzeitig an."),
         ("Kann mein Team die Codes gemeinsam verwalten?", "Ja. Laden Sie Kolleginnen und "
          "Kollegen ein und vergeben Sie Rollen vom Inhaber bis zum Betrachter.")],
        "Dynamische QR-Codes", "Qrumy-Statistik-Dashboard mit Scans pro Tag"),
    "digital-business-card": _p(
        "Digitale Visitenkarte mit QR-Code – Qrumy Card",
        "Erstellen Sie eine digitale Visitenkarte mit QR-Code: Foto, Telefon, E-Mail, Website, "
        "Karte, Social Links und Galerie. Kontakt mit einem Tipp speichern.",
        "Digitale Visitenkarte mit QR-Code",
        "Qrumy Card ist eine mobile Kontaktseite für Personen oder Unternehmen. Ein QR-Code auf "
        "Namensschild, Tisch oder Papierkarte öffnet sie, und Besucher speichern Ihren Kontakt "
        "mit einem Tipp.",
        [("Kontakt mit einem Tipp", "Besucher übernehmen Name, Telefonnummern, E-Mail und Firma "
          "ohne Abtippen ins Adressbuch."),
         ("Immer aktuell", "Position, Nummer oder Foto einmal ändern – alle gedruckten QR-Codes "
          "zeigen die neuen Daten."),
         ("Ihr Look", "Vier Vorlagen (Classic, Modern, Bold, Minimal) in Ihrer Farbe, mit Foto "
          "oder Logo und Titelbild."),
         ("Sehen, was wirkt", "Tägliche Aufrufe, gespeicherte Kontakte und Link-Klicks je "
          "Karte.")],
        ["Karte für eine Person oder ein Unternehmen im Sechs-Schritte-Editor erstellen.",
         "Kontakte, Adresse mit Karte, Social Links und bis zu 12 Galeriefotos hinzufügen.",
         "Veröffentlichen und QR-Code oder Link auf Karten, Namensschildern, in der "
         "E-Mail-Signatur und am Messestand teilen."],
        ["Vertriebsteams und Führungskräfte", "Immobilienmakler und Versicherungsvertreter",
         "Freelancer und Berater", "Messen und Konferenzen"],
        [("Was ist eine digitale Visitenkarte?", "Eine mobile Webseite mit Ihren Kontaktdaten, "
          "die per QR-Code oder Link geöffnet wird – ohne App."),
         ("Was unterscheidet sie von einem vCard-QR-Code?", "Ein vCard-QR-Code speichert feste "
          "Daten im Muster. Eine Qrumy Card ist eine jederzeit änderbare Seite mit Fotos, "
          "Social Links, Karte und Statistik."),
         ("Braucht man eine App, um meinen Kontakt zu speichern?", "Nein. Die Karte öffnet sich "
          "im Browser, „Kontakt speichern“ funktioniert auf iPhone und Android."),
         ("Kann ich Karten für mein ganzes Team erstellen?", "Ja. Legen Sie für jede Person "
          "oder für das Unternehmen eine Karte in derselben Organisation an.")],
        "Digitale Visitenkarte", "Digitale Visitenkarte Qrumy Card auf einem Handy"),
    "digital-menu": _p(
        "Digitale Speisekarte mit QR-Code für Restaurants | Qrumy",
        "Erstellen Sie eine interaktive QR-Speisekarte mit Fotos, Preisen, Varianten und "
        "Allergen-Hinweisen. Gerichte und Preise ohne Neudruck ändern. Gratis in der Beta.",
        "Digitale Speisekarte mit QR-Code für Restaurants",
        "Gäste scannen den Code am Tisch und blättern durch eine schnelle mobile Speisekarte "
        "mit Fotos. Sie ändern Gerichte, Preise und „ausverkauft“-Hinweise in Sekunden – der "
        "gedruckte QR-Code bleibt gleich.",
        [("Fürs Handy gemacht", "Kategorien, Suche, Fotos und drei Ansichten: Liste mit Fotos, "
          "Foto-Raster oder kompakt."),
         ("Echte Speisekarten-Details", "Preise und Aktionspreise, Größen und Extras, Hinweise "
          "wie vegan, scharf, glutenfrei oder Empfehlung des Küchenchefs."),
         ("Ihre Marke und Währung", "Logo, Titelbild, Farbe und Währung (EUR, USD, AZN und "
          "mehr)."),
         ("Infos zum Lokal", "Adresse, Telefon, Öffnungszeiten sowie WLAN-Name und -Passwort "
          "für Gäste.")],
        ["Speisekarte anlegen, Kategorien und Gerichte mit Fotos und Preisen hinzufügen.",
         "Ansicht, Farbe und Sprache der Speisekarten-Buttons wählen.",
         "QR-Code auf Tischaufsteller, Tür oder Kassenbon drucken – und die Karte jederzeit "
         "ändern."],
        ["Restaurants und Cafés", "Bars und Coffeeshops", "Hotels und Zimmerservice",
         "Food-Courts und Liefer-Flyer"],
        [("Ist das eine PDF-Speisekarte?", "Nein. Es ist eine interaktive mobile Speisekarte "
          "mit Suche, Kategorien und Fotos. Auf Wunsch verknüpft Qrumy einen QR-Code auch mit "
          "einer PDF-Karte."),
         ("Muss ich den QR-Code bei Preisänderungen neu drucken?", "Nein. Ändern Sie die Karte "
          "im Dashboard; der gedruckte Code öffnet immer die aktuelle Version."),
         ("Kann ich Gerichte als ausverkauft markieren?", "Ja. Markieren Sie einen Artikel für "
          "heute als ausverkauft oder blenden Sie ihn aus, ohne ihn zu löschen."),
         ("Kann die Speisekarte mehrsprachig sein?", "Jede Speisekarte hat eine eigene Sprache "
          "für Buttons und Hinweise. Legen Sie pro Sprache eine Karte an.")],
        "Digitale Speisekarte", "Interaktive digitale Speisekarte von Qrumy auf einem Handy"),
    "qr-code-survey": _p(
        "QR-Code-Umfrage und Kundenfeedback-Tool | Qrumy",
        "Sammeln Sie Kundenfeedback mit QR-Code-Umfragen. NPS, CSAT, CES, Sterne und 14 "
        "Fragetypen; Ergebnisse kommen live mit Auswertung und CSV-Export.",
        "QR-Code-Umfragen für Kundenfeedback",
        "Platzieren Sie eine kurze Umfrage dort, wo das Erlebnis stattfindet – an der Kasse, "
        "am Tisch, im Zimmer oder auf dem Kassenbon. Kunden scannen und antworten in Sekunden; "
        "Sie sehen Werte und Kommentare sofort.",
        [("Fertige Kennzahlen", "Net Promoter Score (NPS), Kundenzufriedenheit (CSAT) und "
          "Kundenaufwand (CES) werden automatisch berechnet."),
         ("14 Fragetypen", "Bewertungen, Sterne, Einfach- und Mehrfachauswahl, Dropdown, "
          "Ja/Nein, kurzer und langer Text, Datum und Kontaktdaten."),
         ("Eine Umfrage, viele Kanäle", "QR-Code, direkter Link oder Einbettung in Ihre "
          "Website – mit Ihrem Logo und Ihrer Farbe."),
         ("Feedback bearbeiten", "Antworten Kollegen zuweisen, taggen, als erledigt markieren "
          "und alles als CSV exportieren.")],
        ["Umfrage neu erstellen oder mit einer NPS- oder Zufriedenheitsfrage starten.",
         "Veröffentlichen und QR-Code drucken oder Link und Einbettungscode teilen.",
         "Ergebnisse pro Frage verfolgen, auf Kommentare reagieren und Antworten exportieren."],
        ["Restaurants und Hotels", "Einzelhandel", "Praxen und Servicestellen",
         "Events und Schulungen"],
        [("Wie funktionieren QR-Code-Umfragen?", "Kunden scannen den Code mit der Handykamera "
          "und die Umfrage öffnet sich im Browser – ohne App oder Konto."),
         ("Kann Feedback anonym sein?", "Ja. Sie entscheiden, ob Kontaktdaten abgefragt werden: "
          "Pflicht, optional oder gar nicht."),
         ("Was ist NPS?", "Der Net Promoter Score fragt auf einer Skala von 0–10, wie "
          "wahrscheinlich eine Weiterempfehlung ist; Qrumy berechnet den Wert automatisch."),
         ("Kann ich die Umfrage in meine Website einbetten?", "Ja. Jede Umfrage hat einen "
          "QR-Code, einen direkten Link und einen Einbettungscode.")],
        "QR-Code-Umfragen", "Qrumy-Kundenfeedback-Umfrage auf einem Handy"),
    "event-lead-capture": _p(
        "Lead-Erfassung auf Messen und Events per QR-Code | Qrumy",
        "Erfassen Sie Leads auf Messen und Events per QR-Code: Besucher tragen sich in ein "
        "kurzes Formular ein, Sie qualifizieren und exportieren ins CRM.",
        "Lead-Erfassung auf Messen und Events",
        "Besucher scannen den QR-Code an Ihrem Stand und hinterlassen ihre Daten in einem "
        "kurzen Formular. Keine verlorenen Visitenkarten, kein Abtippen nach der Messe – alle "
        "Leads an einem Ort.",
        [("Erfassungspunkte", "Ein eigener QR-Code pro Stand, Aussteller oder Vertriebler – "
          "Sie wissen, wer welchen Lead gebracht hat."),
         ("Schnell nachfassen", "Eine E-Mail zu jedem neuen Lead; Aussteller erhalten einen "
          "privaten Link zu ihren Leads."),
         ("Direkt qualifizieren", "Leads als heiß, warm oder kalt markieren und von neu über "
          "kontaktiert und qualifiziert bis gewonnen führen."),
         ("Export ins CRM", "Alle Leads nach dem Event als CSV – mit Interessen, Notizen und "
          "Einwilligung.")],
        ["Event anlegen und Felder wählen: Telefon, Firma, Position, Interessen, Nachricht.",
         "Erfassungspunkte hinzufügen und QR-Codes für Stände, Namensschilder oder Flyer "
         "drucken.",
         "Aus der Lead-Liste mit Aufgaben nachfassen und dann ins CRM exportieren."],
        ["Aussteller auf Messen", "Konferenz- und Eventveranstalter", "B2B-Vertriebsteams",
         "Produktvorstellungen und Tage der offenen Tür"],
        [("Brauchen Besucher eine App?", "Nein. Sie scannen mit der Handykamera, das Formular "
          "öffnet sich im Browser."),
         ("Wird eine Einwilligung eingeholt?", "Ja. Das Formular hat ein Pflicht-Kästchen mit "
          "Ihrem Text; die Einwilligung wird mit jedem Lead gespeichert."),
         ("Kann ein Veranstalter jedem Aussteller seine Leads geben?", "Ja. Legen Sie pro "
          "Aussteller einen Erfassungspunkt an und teilen Sie dessen private Lead-Seite."),
         ("Welche CRMs werden unterstützt?", "Leads werden als CSV exportiert – das importiert "
          "jedes gängige CRM und jede Tabellenkalkulation.")],
        "Lead-Erfassung", "Qrumy-Formular zur Lead-Erfassung auf einem Handy"),
    "qr-code-asset-management": _p(
        "Inventarverwaltung mit QR-Code und Störungsmeldung | Qrumy",
        "Verwalten Sie Geräte mit QR-Etiketten: Anlagenprofile, Standorte, Wartungsprotokoll, "
        "Dokumente und Störungsmeldungen per Scan – ohne App.",
        "Anlagenverwaltung und Störungsmeldung mit QR-Code",
        "Kleben Sie ein QR-Etikett auf jede Maschine, jeden Raum und jedes Gerät. Wer ein "
        "Problem bemerkt, scannt und meldet es in Sekunden; Ihr Team sieht die komplette "
        "Historie jeder Anlage an einem Ort.",
        [("Störungsmeldung per QR", "Kategorie, Priorität und Foto – Verantwortliche werden "
          "benachrichtigt, dringende Meldungen per E-Mail."),
         ("Standorte und Verantwortung", "Ein Baum aus Gebäuden, Etagen und Räumen und eine "
          "verantwortliche Person je Anlage."),
         ("Wartungsprotokoll und Dokumente", "Serviceeinträge, Anleitungen und Rechnungen "
          "privat bei jeder Anlage."),
         ("Inventar-Export", "Die komplette Anlagenliste mit einem Klick als CSV – mit Codes, "
          "Kategorien und Standorten.")],
        ["Anlagen mit Codes, Kategorien, Standorten und Verantwortlichen anlegen.",
         "QR-Etiketten drucken und auf Geräte, Räume und Fahrzeuge kleben.",
         "Störungsmeldungen erhalten, Wartung protokollieren und die Historie verfolgen."],
        ["Facility-Management", "Hotels und Büros", "Schulen und Hochschulen",
         "Fabriken und Werkstätten"],
        [("Brauchen Meldende ein Konto oder eine App?", "Nein. Gäste, Studierende oder "
          "Mitarbeitende scannen das Etikett, das Formular öffnet sich im Browser."),
         ("Was sieht man nach dem Scan?", "Sie entscheiden: ein öffentliches Profil mit "
          "Basisinformationen und Meldebutton oder nur das Meldeformular."),
         ("Sind Dokumente öffentlich?", "Nein. Anleitungen, Rechnungen und Serviceeinträge "
          "sieht nur Ihr Team."),
         ("Kann ich meinen bestehenden Bestand übernehmen?", "Anlagen-Codes werden automatisch "
          "erzeugt oder Sie nutzen eigene; die ganze Liste lässt sich als CSV exportieren.")],
        "QR-Anlagenverwaltung", "Qrumy-Formular für Gerätestörungen auf einem Handy"),
    "multi-link-page": _p(
        "Multi-Link-Seite mit QR-Code – Link in Bio | Qrumy",
        "Bündeln Sie alle Links auf einer mobilen Seite mit QR-Code: Instagram, TikTok, "
        "WhatsApp, Lieferdienste, Website und mehr. Links jederzeit ändern.",
        "Multi-Link-Seite mit QR-Code",
        "Ein QR-Code öffnet eine aufgeräumte mobile Seite mit all Ihren Links – Social Media, "
        "WhatsApp, Lieferdienste, Buchung und Website. Links ändern Sie jederzeit, der "
        "gedruckte Code bleibt gleich.",
        [("Alle Links auf einer Seite", "Social-Media-Profile, Messenger, Liefer- und "
          "Buchungs-Apps, Dateien und Ihre Website."),
         ("Bekannte Symbole", "Symbole und Farben für Instagram, TikTok, WhatsApp und viele "
          "weitere Plattformen, mit eigenen Button-Texten."),
         ("Nach dem Druck ändern", "Links im Dashboard hinzufügen, entfernen oder umsortieren – "
          "kein neuer QR-Code nötig."),
         ("Scan-Statistik", "Wie viele Personen Ihre Seite öffnen – nach Tag, Gerät und Land.")],
        ["Dynamischen QR-Code erstellen und „Multi-Link und Social Media“ wählen.",
         "Titel, kurze Beschreibung und Links hinzufügen.",
         "QR-Code auf Tür, Verpackung oder Speisekarte drucken oder den Link in der "
         "Social-Media-Bio nutzen."],
        ["Cafés, Läden und Salons", "Creator und Freelancer", "Events und Locations",
         "Verpackungen und Flyer"],
        [("Was ist eine Multi-Link-Seite?", "Eine mobile Seite mit mehreren Links, oft "
          "„Link in Bio“ genannt. Ein QR-Code oder Link öffnet alle."),
         ("Kann ich sie als Instagram-Bio-Link nutzen?", "Ja. Jede Seite hat einen Kurzlink "
          "für jedes Social-Media-Profil und einen QR-Code."),
         ("Kann ich die Links später ändern?", "Ja. Es ist ein dynamischer QR-Code, die Seite "
          "lässt sich jederzeit bearbeiten."),
         ("Was unterscheidet sie von einer digitalen Visitenkarte?", "Eine Multi-Link-Seite "
          "konzentriert sich auf Links. Eine Qrumy Card ist eine vollständige Kontaktseite mit "
          "„Kontakt speichern“, Foto, Karte und Galerie.")],
        "Multi-Link-Seite", "Qrumy-Multi-Link-Seite mit Social Links auf einem Handy"),
    "event-qr-code": _p(
        "Event-QR-Code – Anmeldung, Kalender & Check-in | Qrumy",
        "Erstellen Sie einen Event-QR-Code: Gäste melden sich mit einem Scan an, speichern den "
        "Termin in Google, Apple oder Outlook, erhalten Ticket und Erinnerung. Gratis.",
        "Event-QR-Code mit Anmeldung und Check-in",
        "Ein Scan öffnet Ihre Event-Seite: Datum, Ort, Karte und Online-Link. Gäste melden "
        "sich an, speichern den Termin im Kalender und erhalten ein Ticket mit QR-Code, das Ihr "
        "Team am Eingang scannt.",
        [("Anmeldung mit einem Scan", "Gäste melden sich mit Name und E-Mail auf dem eigenen "
          "Handy an — ohne App. Legen Sie Plätze fest; ist alles belegt, schließt die "
          "Anmeldung."),
         ("In jeden Kalender", "Links für Google Kalender und Outlook.com sowie eine .ics-Datei "
          "für Apple Kalender und Outlook — in der richtigen Zeitzone."),
         ("Tickets und Check-in", "Jeder Gast erhält ein Ticket mit persönlichem QR-Code. Ihr "
          "Team scannt es mit der Handykamera und tippt auf „Einchecken“."),
         ("Erinnerung und Feedback", "Eine automatische E-Mail-Erinnerung am Vortag und nach "
          "dem Event ein Feedback-Link — zum Beispiel zu einer Qrumy-Umfrage.")],
        ["Erstellen Sie einen dynamischen QR-Code und wählen Sie „Event“: Name, Datum, "
         "Zeitzone, Ort oder Online-Link.",
         "Aktivieren Sie die Anmeldung, legen Sie Plätze fest und fügen Sie bei Bedarf einen "
         "Feedback-Link hinzu.",
         "Drucken Sie den Code auf Einladungen, Plakate und Namensschilder. Verfolgen Sie "
         "Anmeldungen und Check-ins auf der Seite des QR-Codes und exportieren Sie sie als "
         "CSV."],
        ["Meetups, Workshops und Konferenzen", "Events in Restaurants und Hotels",
         "Schul-, Hochschul- und Vereinsveranstaltungen", "Produktvorstellungen und Tage der "
         "offenen Tür"],
        [("Was ist ein Event-QR-Code?", "Ein QR-Code, der eine Event-Seite mit Datum, Ort und "
          "Details öffnet. Dort melden sich Gäste an, speichern den Termin und erhalten ein "
          "Ticket."),
         ("Können Gäste den Termin im Kalender speichern?", "Ja. Die Seite hat Buttons für "
          "Google Kalender und Outlook.com sowie eine .ics-Datei für Apple Kalender, Outlook "
          "und andere Kalender-Apps."),
         ("Wie funktioniert der Check-in?", "Jeder Gast erhält einen Ticket-Link mit QR-Code. "
          "Ein bei Qrumy angemeldetes Teammitglied scannt ihn mit der Handykamera und tippt auf "
          "„Einchecken“. Gäste lassen sich auch in der Liste im Dashboard einchecken."),
         ("Kann ich meine eigene Ticketseite nutzen?", "Ja. Fügen Sie einen externen "
          "Anmeldelink hinzu, dann zeigt die Seite statt der Qrumy-Anmeldung einen Button "
          "„Anmelden“."),
         ("Gibt es eine statische Version?", "Ja. Ein statischer Event-QR-Code enthält den "
          "Termin selbst, und das Handy bietet an, ihn im Kalender zu speichern. Anmeldung, "
          "Tickets und Statistiken gibt es dabei nicht.")],
        "Event-QR-Code", "Qrumy-Event-Seite mit Anmeldung und Kalender-Buttons auf einem Handy"),
}
