# Activi AI · Produktentwürfe

Stand 28.12.2026 · lokale HTML-Prototypen, keine Produktfreigabe. Einstieg: [MacAss](macass/main-window.html) · [I-Ass](i-ass/chat.html) · [Builder](agent-builder/dashboard.html) · [Voice](activi-voice/agent-profile.html).

Jede Datei funktioniert ohne Server. Die Navigation zwischen Screens setzt die Ordnerstruktur voraus. Die Seiten enthalten die freigegebenen CSS-Tokens, drei WOFF2-Dateien und das unveränderte Signet 04 (activi-a.svg, 40 px breit, 10 px Freiraum, weißer Grund auch im Nachtmodus). Das Favicon wird ausschließlich für den Browser-Tab verwendet. Lizenzen stehen im HTML. Die geteilte Hell-Dunkel-Schaltfläche wechselt vom hellen Startzustand in die Graphitansicht, soweit der Browser Sitzungsspeicher für lokale Dateien erlaubt. Keine echten Schlüssel eingeben. Keine Speicherung von Eingaben über einen Seitenwechsel hinweg, keine API-Aufrufe, Audioaufnahmen, Nachrichten, Abrechnungen oder Deployments. Namen, Chats, Zustände und Kennzahlen sind Beispieldaten. Die Demo verknüpft ausgewählte Abläufe, nicht jeden Datensatz über alle Screens hinweg.

## UX-Variante Helltürkis · verbindlich für diese Prototypen

Nicht nur das Signet wechseln: Navigation, Arbeitsflächen, Listen, Suchfelder, Rahmen, Icons und Aktionen gemeinsam gestalten. Heller Start auch bei dunklem Betriebssystem. Weiß für Arbeitsflächen, Cyan mit Weiß abgetönt für die Umgebung, Graphit für Text, Petrol für Symbole. Dunkelansicht auf --brand-graphite mit helleren Graphitflächen, nicht auf Navy. Technische Angaben wie Uhrzeiten stehen am Desktop rechts neben dem Inhalt; auf schmalen Screens stehen sie darüber. Hauptaktionen bleiben türkis. Die Nuancen werden im CSS aus vorhandenen CI-Farben gemischt.

Abgrenzung: Die CI 02 im Repo sieht Navy und Cyan vor, inklusive --dark-bg und --dark-surface. Sie enthält keine automatische Layout- oder Themenwahl anhand des Logos (Ausgangsstand 5e582779a). Für die Screens gelten die neuen [Repository-Regeln](../../../../AGENTS.md) und der [UX-Guide](UX-GUIDE.md). Die hier beschriebene Zuordnung ist ein UX-Auftrag, keine nachträgliche Änderung der Markenfreigabe.

## Gestaltungsregeln

Quelle: approved/BRAND-GUIDE.md, tokens/design-tokens.css und .json sowie logo/usage-guidelines.md in der freigegebenen Activi-AI-CI. Outfit 570 für Produkttitel, Inter für Text, JetBrains Mono für Zeit, Code und Tasten. Die frühere Variante benutzte im UI irrtümlich das Browser-Favicon. Maßgeblich sind docs/ci-handover.md, approved/products/naming-system.md und die vier Produktseiten aus dsactivi-2/CI-Desings, main 5e582779a. Signet 04 ist bytegleich mit a-verlauf.svg. Die Verlaufspunkte bleiben erhalten, einschließlich Navy. Es gibt dort kein separates, rein türkises Paket.

Auf Wunsch ist die Rolle der Hauptaktion in beiden Modi mit --brand-accent (#22DAE8) und --neutral-950 (#07182C) belegt, statt im Tagmodus die Navy-Voreinstellung zu übernehmen. Diese Zuordnung gilt für die Prototypen, nicht als Änderung der CI. Ausgewählte Zeilen erhalten eine schmale türkise Kante, technische Angaben nutzen Mono. Chats verzichten auf eine zweite farbige Blase für längere Assistentenantworten am Desktop. Dünne Trennlinien ersetzen Karten im Anrufverlauf, eine gemeinsame Kennzahlenleiste ersetzt Einzelkacheln. Petrol bzw. Cyan zeigt Fokus. Status steht immer auch in Worten. Transparente Flächen und Verläufe mischen nur CI-Rollen. Keine zusätzliche Produktpalette.

Das Tokenpaket gibt keine Abstands- oder Radiusreihe vor. Das Layout nutzt ein 4-px-Raster: 4–8 px für zusammengehörige Beschriftungen, 12–16 px zwischen Bedienelementen, 24 px zwischen Bereichen. Runde Sprachaktionen sind vom rechteckigen Editor unterscheidbar. Reduzierte Bewegung schaltet die Wellenanimation ab. Die Kurve zeigt Aktivität, keine Messung. Lucide-Linienicons statt plattformgebundener Symbolfonts. Der lokale Stilindex ergab Data-Dense Dashboard und Voice-First Multimodal, der Chart-Index Trend Over Time. Für Chat und Command-Palette gab es keinen direkten Treffer: Hier gelten die Tastatur- und Plattformvorgaben aus dem Briefing. Material-Mobile und SaaS-Paletten wurden nicht als CI übernommen.

## Abgleich mit dem Code

Graphify MCP, Workspace denis-s-workspace: query_graph, graphify_explore und graphify_file_neighbors je Repo. Nachbarschaften: AppView.swift, session.py, app/main.swift und docs/architektur.md. Abgleich mit den folgenden GitHub-Ständen auf main. Der Code hat Vorrang vor dem Index. „Vorschlag — noch nicht implementiert“ bezeichnet den nicht als bestehend belegten Teil im jeweiligen untersuchten Repo, nicht den Status anderer Produkte oder Branches.

### MacAss · [MacASS · db980ed274](https://github.com/dsactivi-2/MacASS/tree/db980ed274d6a8efaf76c90c0de8bfe1259fd60e)

VoiceAgent/App/AppView.swift wechselt zwischen Text, Sprache und Vision; Chat/ChatView.swift liest session.messages. ControlBar/ControlBar.swift enthält Medien- und Bildschirmaktionen. Settings/AgentConfiguration.swift und SettingsView.swift verwalten name, tokenServerID und dispatchName. Kein konkreter REST-Pfad aus diesen Views abgeleitet.

- [Hauptfenster](macass/main-window.html): Gespräche links, aktuelle Sitzung rechts. Der Composer bleibt beim Scrollen zugänglich. Vorschlag — noch nicht implementiert: durchsuchbare sitzungsübergreifende Historie.
- [Kompaktmodus](macass/compact-mode.html): Vorschlag — noch nicht implementiert. Nur letzte Antwort und Eingabe, damit die Arbeitsfläche sichtbar bleibt. ⌘J öffnet, Esc führt zurück.
- [Einstellungen](macass/settings.html): Agent und Dispatch-Daten vor Darstellung. Vorschlag — noch nicht implementiert: Modell, API-Key, frei belegbare Kürzel und Theme-Auswahl. Die Demo nutzt feste Kürzel.
- [Schnellaktionen](macass/command-palette.html): Vorschlag — noch nicht implementiert. ⌘K, direkt fokussierte Suche, Pfeiltasten, Enter, Esc. Browser können Systemkürzel abfangen; Schaltflächen bleiben verfügbar.
- [Mitteilung](macass/notification.html): Vorschlag — noch nicht implementiert. Rechts oben, Ergebnis und Hinweis auf ausstehenden Versand getrennt; kein automatisches Verschwinden beim Lesen.
- [Menübar](macass/menubar.html): Vorschlag — noch nicht implementiert. Status vor Aktionen; Trennen steht abgesetzt. Das Menü ist als Fensterstudie dargestellt, kein macOS-Systemelement.

### I-Ass · [kestrel · 759103255a](https://github.com/dsactivi-2/kestrel/tree/759103255acb21f323a6ddd07d9ab60c934ec194)

Graphify zeigt die Automationslogik. Die iOS-Oberfläche ist im Code zusätzlich belegt: ios/KestrelPhone/App/KestrelPhoneApp.swift enthält Kontrollstatus, Empfänger, Inhalt, Einzelentscheidung, Voice und Stopp. Widgets/KestrelLiveActivity.swift zeigt Aufgabe, Schritt, Mikrofon und Stopp. docs/PROTOCOL.md beschreibt NDJSON mit task.stop, approval.decide und action.execute, src/kestrel/mcp_server.py tools/list und tools/call. Das ist kein Chat-REST-Backend.

- [Chat](i-ass/chat.html): Vorschlag — noch nicht implementiert: Bubble-Chat um die bestehende Freigabe. Konkreter Inhalt vor der Entscheidung, kein automatisches Ja. Der Stopp bleibt außerhalb des scrollenden Verlaufs.
- [Liste](i-ass/chat-list.html): Vorschlag — noch nicht implementiert. Suche und neuer Chat oben, Wechsel zwischen Verlauf, Stimme und Optionen unten.
- [Stimme](i-ass/voice-mode.html): Mikrofon und Stopp sind belegt. Vorschlag — noch nicht implementiert: Vollbildwelle, Pausenzustand und Übergang zum Entwurf. Text trägt den Zustand auch ohne Animation.
- [Einstellungen](i-ass/settings.html): Vorschlag — noch nicht implementiert. Profil, Modell, Stimme und Benachrichtigung gebündelt. Haptik für die native Umsetzung: kurzer Impuls bei Aufnahmebeginn, deutlicher Impuls bei Stopp, keine Vibration für jeden Pegelwechsel.
- [Teilen](i-ass/share-sheet.html): Vorschlag — noch nicht implementiert. Text oder Bildbeispiel vor der Aufgabe prüfen, keine ungefragte Weitergabe.
- [Widgets](i-ass/widget.html): Vorschlag — noch nicht implementiert. Klein startet Sprache, mittel bietet zusätzlich Text und Verlauf.
- [Sperrbildschirm](i-ass/lock-screen-widget.html): Live Activity und Stopp belegt. Vorschlag — noch nicht implementiert: separater Schnellstart. Kein Nachrichtentext auf gesperrtem Gerät. Statusleiste, Dynamic Island und Home-Indikator sind Simulationen. Berührbare Aktionen mindestens 44 CSS-px als Entsprechung für 44 pt; Safe-Area-Inset zusätzlich berücksichtigt.

### Activi Agent Builder · [activi-agent-builder · 615e90b55f](https://github.com/dsactivi-2/activi-agent-builder/tree/615e90b55f264f1d191846b70bbf29df2fb0d85c)

Lokale Einzelplatz-App. programm/seite/index.html und seite.js zeigen Einsatz, Richtung, Gesprächslage, Firma, Modell, Stimme, Werkzeuge und Telefon. programm/bauen.py prüft Angaben und erzeugt Prompt und Agent. GPT Live und GPT Realtime bleiben getrennt. programm/server.py stellt /api/start, /api/entwurf, /api/vorschau, /api/bauen, /api/auftrag, /api/agenten und /api/agent bereit. Kein Zugriff der HTML-Demos auf diese Routen.

- [Dashboard](agent-builder/dashboard.html): vorhandene Agentenliste, Online-Status und Laden als Vorlage. Vorschlag — noch nicht implementiert: Aktivitätszeiten, Start/Stopp als Betriebszustand, direktes Bearbeiten und Duplizieren. Suche und Statusfilter vor der Tabelle; fünf Zeilen je Seite, klickbare Spaltenköpfe. Tablet: Navigation oberhalb der Tabelle.
- [Agent-Editor](agent-builder/agent-editor.html): Konfiguration links, Vorschau rechts, sekundäre Werkzeuge aufklappbar. Vorschlag — noch nicht implementiert: eingebetteter Test-Chat mit aktualisierter Begrüßung statt separatem Sprachtest.
- [Prompt](agent-builder/prompt-editor.html): Vorschau ist belegt. Vorschlag — noch nicht implementiert: freie Bearbeitung, hervorgehobene {{Variablen}}, Einfügen an der Auswahl und lokale Versionsliste. Syntax ist Konzept, kein zugesagtes Templateformat.
- [Telefonie](agent-builder/phone-management.html): ausgehende SIP-Trunk-ID belegt. Vorschlag — noch nicht implementiert: Rufnummernzuordnung und Anruflog mit Filter, Sortierung und Seitenwechsel.
- [Analyse](agent-builder/analytics.html): Vorschlag — noch nicht implementiert. Chart.js 4.6.4 lokal eingebettet. Linie für Tagesverlauf, Textalternative für exakte Werte, Balken für Anteile. Sieben oder vierzehn Tage. Erfolg meint erreichtes Gesprächsziel, nicht bloß Verbindung.
- [Einstellungen](agent-builder/settings.html): Schlüssel, Zahlungsweg und Ergebnis-Webhook lehnen sich an das Formular an. Vorschlag — noch nicht implementiert: zentrale Kontoverwaltung, Team, Rechnungsansicht und Kosten. Keine Mehrmandantenfähigkeit vorausgesetzt.
- [Deployment](agent-builder/deployment.html): Projekt, Region, Bestätigung und Auftragsstatus entsprechen dem Ablauf. Vorschlag — noch nicht implementiert: Versionshistorie und Rollback. Protokollzeilen sind Beispiele.

### Activi Voice · [Activi-Voice-Ing · 412cb81231](https://github.com/dsactivi-2/Activi-Voice-Ing/tree/412cb8123195e41e5597666ec56ca73d419ec9fe)

README.md und docs/architektur.md beschreiben A.V.I. als Baukasten mit LiveKit, SIP und Webhooks. builder/__init__.py und builder/tools/__init__.py enthalten keine Endnutzerlogik. Keine Endnutzer-Routen oder gespeicherten Transkriptmodelle nachgewiesen. LiveKit-Dokumentation zu AgentSession und Transkription ist kein Implementierungsnachweis.

- [Anruf](activi-voice/call-interface.html): Vorschlag — noch nicht implementiert. Verbinden, Sprechen, Zuhören, Stumm und Ende in Text; Auflegen zentral zwischen zwei Audioaktionen.
- [Verlauf](activi-voice/call-history.html): Vorschlag — noch nicht implementiert. Zeitraumfilter, Thema, Zeitpunkt und Ergebnis machen die Gespräche ohne Aufklappen unterscheidbar.
- [Transkript](activi-voice/transcript.html): Vorschlag — noch nicht implementiert. Ergebnis oben, darunter Sprecher und Zeit je Absatz, Inter 20/30 für längeres Lesen.
- [Profil](activi-voice/agent-profile.html): Vorschlag — noch nicht implementiert. Klare KI-Kennung, Zweck und Vorbereitung vor dem Anruf.
- [Embed](activi-voice/embed-widget.html): Vorschlag — noch nicht implementiert. Unten rechts minimierbar, Anruf vor Texteingabe. Keine Website-Integration oder Datenerhebung.

## Prüfung

Chrome offline über Playwright: 25 Dateien × 2 Breiten × 2 Themes. 1280 px und 390 px, Builder 1280 px und 820 px, jeweils 844 px hoch. Geprüft: Schriftdateien laden, Logo, Theme-Wechsel, horizontale Seitenüberläufe, iOS-Aktionsgrößen und lokale Linkziele. Interaktionstests u. a. für Tastaturpalette, Freigabe, Stopp, Suche, Seitenwechsel, Versionen, Chart-Zeitraum, Deployment-Demo und Gesprächsende. Keine Prüfung auf echten Apple-Geräten, mit VoiceOver oder gegen produktive Dienste.