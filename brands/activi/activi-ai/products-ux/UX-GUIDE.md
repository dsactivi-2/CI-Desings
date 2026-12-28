# Activi AI · UX-Regeln für alle vier Produkte

Diese Regeln gelten für `products-ux/`, nicht für den [Markenexport](../approved/BRAND-GUIDE.md). Ziel ist eine ruhige, technische Geschäftsanwendung. [Alle 25 Screens und ihr Funktionsstand](DESIGN-DECISIONS.md).

## Farbe und Signet

- Ohne explizite Wahl hell starten, auch bei dunklem Betriebssystem. Den Modus über eine beschriftete Schaltfläche wechseln. Die letzte bewusste Wahl darf innerhalb der Sitzung erhalten bleiben.
- Hell: weiße Arbeitsflächen, mit Weiß abgetöntes Helltürkis für die Umgebung, Graphit für Text, Petrol für aktive Schrift auf hellem Grund. Dunkel: Graphit als Bühne, mit Weiß aufgehelltes Graphit für Karten, helle Schrift und Cyan für Fokus. Keine dunkelblauen Seiten, Listen, Seitenleisten, Suchfelder oder Dialoge.
- Hauptaktion: `--brand-accent` mit `--neutral-950` als Text. `--brand-ice` für Interaktion. Navy-Anteile im unveränderten Logo sind kein Anlass für Navy-Flächen. Keine neuen Grundfarben; Nuancen nur aus den [CI-Tokens](../approved/tokens/design-tokens.css) mischen.
- [Signet 04](../approved/logo/activi-a.svg) auf Weiß, mindestens 40 px breit und ringsum ein Viertel der Breite frei. Im Graphitmodus eine weiße Trägerfläche beibehalten. Das Browser-Favicon gehört nur in den Tab. Keine Produktfarben im Signet. Outfit 570 für Namen und Titel, Inter für Lesetext und JetBrains Mono für technische Angaben.

## Layout und Bedienung

Gemeinsame Abstände: 4–8 px für zusammengehörige Elemente, 12–16 px für Aktionen, 24 px für Bereiche. Eine klare Hauptaktion, wenig Rahmen, keine verschachtelten Karten ohne funktionalen Grund. Zustände nie nur durch Farbe zeigen. Tastaturfokus, reduzierte Bewegung und lesbare Fehlerzustände erhalten.

- [MacAss](macass/main-window.html): Verlauf links, Arbeitsfläche rechts. Eingabe bleibt erreichbar. Palette per Tastatur bedienen.
- [I-Ass](i-ass/chat.html): Daumenbereich und Safe Areas freihalten. Mindestens 44 pt für Aktionen. Empfänger und Inhalt vor Freigabe zeigen, Stopp direkt erreichbar halten.
- [Agent Builder](agent-builder/dashboard.html): dichte, scanbare Tabellen, klare Spalten und Filter. Auf Tablet die Navigation über den Inhalt setzen. Diagramme mit Textalternative.
- [Activi Voice](activi-voice/call-history.html): Suche und Zeitraum gemeinsam über der Liste, Zeit rechts oder mobil über dem Titel. Gesprächszustände in Worten, Auflegen eindeutig von Audiooptionen trennen.

## Abnahme vor einem Push

1. 25 eigenständige HTML-Dateien: MacAss 6, I-Ass 7, Builder 7, Voice 5. Keine externen Fonts, CDN-Aufrufe, echten Schlüssel oder produktiven Aktionen. Lizenzhinweise erhalten.
2. Offline im Browser prüfen: 1280 px sowie 390 px (Builder 820 px), je hell und dunkel. Bei dunkler Systempräferenz und leerem Sitzungsspeicher zusätzlich den hellen Start prüfen. Logo, Schrift, Fokus, Hauptaktion, große Hintergrundflächen, Lesbarkeit und Überlauf kontrollieren.
3. Relative Links, Filter, leere Listen, Tastaturpalette, Freigabe/Stopp, Versionswechsel und Anrufende testen. Den Anrufverlauf als Referenz in beiden Modi ansehen. Geänderte Funktionsannahmen in den Designentscheidungen dokumentieren.
4. Die bestehenden Paketprüfungen aus der [Übergabe](../../../../docs/ci-handover.md) ergänzen diese Prüfung, ersetzen sie aber nicht.
