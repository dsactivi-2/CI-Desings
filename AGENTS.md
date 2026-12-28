# Arbeiten in CI-Desings

Vor Änderungen [Übergabe und Prüfungen](docs/ci-handover.md) lesen. Im Zielpfad nach weiteren Vorgaben suchen. Nur beauftragte Dateien ändern. Keine Zugangsdaten, lokalen Profile, Caches oder persönlichen Dateien übernehmen.

## Activi AI: erst den Anwendungsbereich bestimmen

- Markenpaket: [Brand Guide](brands/activi/activi-ai/approved/BRAND-GUIDE.md), [Logoregeln](brands/activi/activi-ai/approved/logo/usage-guidelines.md) und [Produktnamen](brands/activi/activi-ai/approved/products/naming-system.md) lesen. Nur `approved/` ist Quelle des Markenexports. `concepts/` ist keine Freigabe.
- Produktoberflächen: [UX-Regeln](brands/activi/activi-ai/products-ux/UX-GUIDE.md) und [Designentscheidungen](brands/activi/activi-ai/products-ux/DESIGN-DECISIONS.md) lesen. Hier gilt die Helltürkis-Variante für das gesamte Layout, nicht das Navy-Standardthema des Markenpakets. Weder das Favicon als App-Logo einsetzen noch die Hintergrundrollen ungeprüft übernehmen.
- Änderungen an der Produkt-UX nicht nach `approved/` oder `concepts/` zurückschreiben. Bei einem Konflikt mit einer neuen Freigabe zuerst den Geltungsbereich klären.

## Prüfung und Übergabe

Produktfunktionen am aktuellen Quellcode prüfen. Vorschläge und Simulationen benennen. Markenprüfung und separate UX-Prüfung ausführen; die Paketprüfung allein deckt die Screens nicht ab. Prüfergebnisse und Grenzen nennen.

Von aktuellem `main` abzweigen, nur beauftragte Pfade stagen und den Diff prüfen. Push und Merge benötigen jeweils Auftrag. Änderungen per Pull Request einreichen, keine Selbstfreigabe und kein Umgehen der Schutzregeln. Keine Veröffentlichung oder Deployments aus einem Designauftrag ableiten.
