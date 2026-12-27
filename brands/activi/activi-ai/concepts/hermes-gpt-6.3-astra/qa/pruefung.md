# Prüfung · Activi AI

## Rekonstruktion

Die PNGs `activi-a-ai-logo-gradient-transparent.png` und
`activi-a-ai-logo-gradient-white.png` messen jeweils 904 × 1024 px.
Beide zeigen weiche Kanten. Bei der transparenten Version kommen ein
heller Saum und ein schmaler Streifen ganz links hinzu. Diese gehören
nicht zum neuen Signet. Die weiße Vorlage dient als Konturreferenz.

`extract-colors.py` mit Python, NumPy und Pillow liest beide Originale aus
Downloads/Sortiert/Bilder. Das Skript sucht je Balken die Verlaufsachse
mit geringem Farbfehler und nimmt den Median in 13 Abschnitten. Der erste
Wert der Ausgabe ist der mittlere quadratische Fehler, der zweite die
horizontale Richtung relativ zur vertikalen. Danach folgen die Farben.

- Links oben `#22DAE8`, dunkel nahe dem Fuß `#082A58`.
- Rechts oben `#09315A`, rechts unten `#29DFF3`.
- Schrift `#404041`, gemessen im Inneren des I.

## Übernahme und Kontrolle

01 und 04 wurden bytegleich aus der Auswahl übernommen. Das zweite A
verwendet dieselbe Geometrie wie das erste mit Versatz 175. Beim Rendern
in Chrome mit 340 × 119 und 129 × 119 px betrug die maximale Differenz
zum Einzelzeichen an beiden Positionen 4 von 255 je RGBA-Kanal.

Schrift 01 verwendet die WOFF2-Datei aus dem Schriftvergleich bei Gewicht 570.
Die Wortmarken sind eigenständige Pfade, das A.AI-Zeichen ist davon
unabhängig. Die Prüfung betrifft die ausgewählten SVGs und ist kein
Nachweis einer pixelidentischen Rekonstruktion der historischen PNGs.

## Bildschirm

Zehn HTML-Seiten bei 390 und 1440 px in Chrome, je hell und dunkel.
Alle drei Schriften geladen. Vierzehn SVGs separat gerendert.

Kleinster berechneter Kontrast von Text, Begleittext, Hervorhebung,
Alternativaktion und vier Statusfarben auf Hintergrund und Kartenfläche:
5,61:1 hell, 7,37:1 dunkel. Aktionsbeschriftung: 14,17:1 bzw. 10,43:1.
Die Werte gelten für diese Paare, nicht für beliebige Palettenkombinationen.
