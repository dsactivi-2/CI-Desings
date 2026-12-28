# Übergabe · CI-Desings

## Auftrag und Ziel

Für Activi AI liegt das freigegebene Paket unter
`brands/activi/activi-ai/approved/`. Nur diesen Stand ausliefern.
`concepts/hermes-gpt-6.3-astra` ist eine separate Arbeitskopie. Neue
Entwürfe ändern die Freigabe nicht. Stand vor Einführung: `d096b32`.

Logo 01 ist die geometrische A.AI-Fassung, 04 das A. Für Wortmarken
und Überschriften gilt Outfit 570. Inter bleibt Leseschrift, JetBrains
Mono für technische Angaben. Produkte: Activi Agent Builder, Activi Voice,
MacAss für MacBook und I-Ass für iPhone.

## Produkt-UX

Die [Repository-Regeln](../AGENTS.md) unterscheiden Markenexport und App-Design.
Die [Helltürkis-Variante](../brands/activi/activi-ai/products-ux/UX-GUIDE.md)
liegt neben `approved/`. Die [Screenübersicht](../brands/activi/activi-ai/products-ux/DESIGN-DECISIONS.md)
verlinkt alle Prototypen. Diese gehören nicht ins Marken-ZIP. Die Paketchecks
prüfen `approved/` und `concepts/`; die Produkt-UX separat nach UX-Guide testen.

## Verfahren für Agenten

1. Vom aktuellen main abzweigen. Nur beauftragte Pfade ändern.
2. Beide betroffenen Pakete prüfen, besonders die relative Verlinkung.
3. Pull Request nach main öffnen. Vier grüne GitHub-Actions-Checks,
   aktueller Branch und erledigte Diskussionen sind das Ziel. Keine
   Selbstfreigabe erfinden. Merge nur bei Auftrag und grünen Checks.
4. Nach Merge den Stand auf main und den Push-Lauf kontrollieren.
   Bei Regressionen Revert-PR statt Force-Push. Defekte Checks reparieren,
   nicht überspringen. Regeln nur mit Freigabe ändern.

## Prüfungen und Grenzen

- Gitleaks: ausgecheckte Git-Historie, Ausgabe maskiert. Bei Fund zuerst
  Zugang sperren bzw. rotieren. Keine Geheimnisse in Logs oder Issues.
- pip-audit: Hash-Lock für Python 3.12, Linux x64, einschließlich transitiver
  Abhängigkeiten. Kein Vollscan der Runner- oder Browser-Installation.
  Eingaben in requirements.in und Lock zusammen aktualisieren.
- Design QA: SVG-Struktur, Referenzen, Schriftdateien und Lizenzdateien,
  lokale HTML-Links, CSS gegen Farbwerte, Schriftvorgaben und Paketexport.
  Kontrast mindestens 4,5:1 für ausgewählte Textrollen, nicht für Logos.
- Browser QA: Chrome offline, 390 und 1440 px, hell und dunkel. Prüft
  Bilder, Outfit, Seitenfehler und Überlauf. Kein Pixelvergleich und kein
  vollständiger Barrierefreiheitstest. Sichtkontrolle bleibt erforderlich.

Die Jobs laufen bei PRs nach main, bei Push auf main, manuell und montags
um 05:19 UTC. Sie benötigen keine eigenen Secrets. Checkout ohne gespeicherte
Credentials; Workflow-Token nur lesend. Keine Veröffentlichung von Designs.

## Befund aus der Einführung

Der ursprüngliche Pflichtcheck „Prüfungen (Mac)“ hatte keinen Workflow.
Der erste Audit meldete CVE-2026-137940 bei Pillow 13.0.0. Der betroffene
ImageMath-Pfad wird zur Farbanalyse nicht benötigt. Beide PNG-Leser wurden
auf PyPNG umgestellt, ohne Ausnahmeregel. Die Vergleichsmessung an den
beiden Original-PNGs lieferte die gleichen Hexwerte. Originale sind nicht
im Repo; die Farbmessung ist kein automatischer CI-Test.

## Lokal reproduzieren

Python 3.12, Chrome, Gitleaks, uv. Aus dem Root ausführen:

```sh
python3 scripts/quality.py
uv run --no-project --python 3.12 --with-requirements requirements.txt \
  python scripts/quality.py --browser
uvx pip-audit==2.10.1 --disable-pip --require-hashes --strict -r requirements.txt
gitleaks git --redact --no-banner --log-opts="--all"
python3 scripts/brand.py export
```

Der Export erstellt `dist/activi--activi-ai.zip` und überschreibt nichts.
Für einen neuen Lock nach bewusster Änderung der Eingaben:

```sh
uv pip compile --no-header --no-annotate --generate-hashes \
  --python-version 3.12 --python-platform x86_64-unknown-linux-gnu \
  requirements.in -o requirements.txt
```

## Abnahme und Status

Maßgeblich sind die [Läufe](https://github.com/dsactivi-2/CI-Desings/actions)
und die effektiven Regeln, nicht eine statische Erfolgsmeldung hier.

```sh
gh api repos/dsactivi-2/CI-Desings/rules/branches/main
gh run list --branch main --limit 3
```

Dieser Auftrag umfasst weder Plugin-Installation noch Agentenprofile.
