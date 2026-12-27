# Activi AI · Corporate Identity 02

[Brand Sheet öffnen](examples/brand-sheet.html) ·
[Anwendung](logo/usage-guidelines.md) · [Produkte](products/naming-system.md)

## Festgelegte Zeichen

- [01 · A.AI](logo/a-ai-verlauf.svg) ist das vollständige Bildzeichen.
  Es besteht aus dem A, einem Punkt, dem gleichen A und einem I-Balken.
  Alle Teile sind gezeichnet. Es gibt kein vorangestelltes fünftes Element.
- [04 · A](logo/a-verlauf.svg) ist das kompakte Signet für kleine Flächen,
  App-Starts und Profilbilder. Die beiden Verläufe bleiben gegenläufig.
- [Schrift 01 · activi ai](logo/wortmarke-activi-ai.svg) ist die ausgeschriebene
  Wortmarke für Situationen, in denen der Name sofort lesbar sein muss.
  Outfit 570, Laufweite −0,035 em, Navy mit „ai“ in dunklem Petrol.

Pro Fläche nur einen Absender verwenden. Im Satz heißt die Marke Activi AI.
Die Zeile „KI, die mitarbeitet.“ ist ein optionaler Claim, kein Logoteil.

## Produktfamilie

- [Activi Agent Builder](products/agent-builder.html) für den Aufbau von
  Voice-Agenten und [Activi Voice](products/activi-voice.html) als Plattform.
- [MacAss](products/macass.html) für das MacBook.
- [I-Ass](products/i-ass.html) für das iPhone.

## Farbsystem

- Primary Navy `#082A58`: Absender, Hauptaktion und dunkle Fläche.
- Accent Cyan `#22DAE8`: Fokus auf dunklem Grund. Auf Weiß stattdessen
  `#006E7A` für Text verwenden. Auf Cyan steht Nachtblau `#07182C`.
- Secondary Violet `#6045B7`: hebt eine zweite Aktion von Petrol und
  Cyan ab, ohne mit Rot oder Grün um die Statusbedeutung zu konkurrieren.
- Neutral 50–950: 50 als helle Bühne, 200 als Trennlinie, 600 für
  Begleittext, 950 als Schrift und dunkle Bühne. Im Dark Mode werden
  Karten heller als der Hintergrund, nicht dunkler.
- Status mit Text oder Symbol ergänzen: Erfolg, Warnung, Fehler, Info.
  Dezente Trennlinien nicht als einzigen Hinweis auf Eingabefelder nutzen.

[CSS](tokens/design-tokens.css) mit dem benachbarten Ordner fonts kopieren.
Ohne Vorgabe gilt das Systemthema. `data-theme="light"` oder
`data-theme="dark"` am Wurzelelement überschreibt es.

```css
@import url(./tokens/design-tokens.css);

body { background: var(--bg); color: var(--text); }
button { background: var(--action); color: var(--onAction); }
:focus-visible { outline: 2px solid var(--highlight); outline-offset: 4px; }
```

[DTCG](tokens/design-tokens.json): brand und neutral sind Basisfarben,
left und right die äquidistanten Verlaufspunkte von oben nach unten.
light und dark enthalten dieselben Rollen. type enthält je Stufe Familie,
Größe, Zeilenhöhe, Gewicht und Laufweite. Farben sind sRGB.

## Schrift

Outfit 570 ist die einzige Markenschrift für Wortmarken, Produktnamen
und Überschriften. Die SVG-Exporte der Wortmarken enthalten Pfade.
Inter bleibt für Lesetext, JetBrains Mono für technische Beschriftungen.
Die Schriften und Lizenztexte liegen lokal in fonts. Keine CDN-Abhängigkeit.

CSS-Klasse, Größe/Zeilenhöhe in px und Gewicht:

- `type-display`: 72/76, 570
- `type-h1`: 52/58, 570
- `type-h2`: 36/42, 570
- `type-h3`: 28/34, 570
- `type-h4`: 22/28, 570
- `type-h5`: 18/24, 570
- `type-h6`: 16/22, 570
- `type-lead`: 20/30, 400
- `type-body`: 16/25, 400
- `type-small`: 14/21, 400
- `type-caption`: 12/18, 500
- `type-mono`: 13/20, 500

## Vorlagen

- [Visitenkarte](examples/business-card.html) mit editierbaren Musterdaten.
- [Social Header](examples/social-headers.html) für LinkedIn und X.
- [Startbilder](examples/splash-screen.html) für MacAss und I-Ass.
- [Prüfprotokoll](qa/pruefung.md) mit Quellen und Grenzen.
