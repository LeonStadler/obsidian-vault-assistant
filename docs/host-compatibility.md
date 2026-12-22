# Host-Kompatibilität und Abnahme

## Prüfung auf Apple Silicon — 2026-12-22

Grok Build `3.35.11` importierte und aktivierte ein isoliertes Test-Plugin mit künstlichem Vault. Nach Korrektur der Textantwort von `choose_vault` führte der echte Host die explizite Verbindung über `connect_vault` und `get_vault_status` erfolgreich aus. Der Host zeigte sieben Skills sowie zunächst 13 und nach Verbindung 27 MCP-Werkzeuge an. Ein erneuter Test im echten Host las die künstliche Testnotiz mit `read_text_file`, änderte sie mit `edit_file` und las die Änderung wieder aus. `open_vault_context` zeigte die eingebettete Oberfläche; die Testnotiz ließ sich öffnen, als Markdown-Vorschau anzeigen, bearbeiten und ausdrücklich speichern. Die gespeicherte Datei wurde anschließend lokal überprüft. Die direkte Kontextübergabe aus der MCP-App wird vom Host als nicht unterstützt angezeigt. Nativer Ordnerdialog, Abbruch, Neustart, Ausschlüsse, gemeinsame Host-Nutzung und weitere UI-Aspekte bleiben offen; eine vollständige Abnahme ist damit nicht erteilt. Das isolierte Test-Plugin wurde deinstalliert; die temporäre Marketplace-Quelle war nach ihrer Entfernung nicht mehr sichtbar.

Weitere echte Grok-Prüfung: Ordnernavigation und Dateinamensuche funktionierten. Beide Einstellungsschalter ließen sich nach Umstellung auf ein kompatibles gemeinsames MCP-Werkzeug speichern. Die deaktivierte Schreibfreigabe verhinderte das Erstellen einer künstlichen Datei; Grok zeigte dabei zunächst wegen inkompatibler strukturierter Fehlerdaten einen Schemafehler. Die Fehlerantwort wurde anschließend korrigiert und automatisiert geprüft; der erneute Live-Nachtest dieser Fehlermeldung steht noch aus. Eine parallele MCP-Änderung an der geöffneten Testnotiz führte beim Speichern des älteren UI-Entwurfs zu einer Konfliktmeldung; der Entwurf blieb erhalten und die externe Änderung wurde beim Neuladen angezeigt. Der Klick auf „Vault wechseln“ zeigte in diesem Test keinen sichtbaren Ordnerdialog. Ausführliche Prüfung von nativem Abbruch, Auswahl und Wiederverbindung, expliziten Ausschlüssen, zwei verschiedenen Hosts, Themes und Tastatur bleibt offen.

Die installierte Codex-Version `0.16.1` beantwortete einen echten Statusaufruf mit `ready` und einen Aufruf zum Öffnen des Vault-Browsers mit `appMode: browser`. Die Anzeige und weitere Interaktionen konnten wegen verweigerter Computersteuerung nicht geprüft werden; der geänderte Branch wurde nicht in Codex abgenommen. Claude wurde auf Wunsch nicht installiert oder getestet.

## Erneute Prüfung — 2026-12-21

Auf Apple Silicon wurden alle zehn macOS-Testpakete gebaut und ihre Metadaten und MCPB-Schemas geprüft. 84 MCP-Smoke-, 37 Multi-Host- und 20 UI-Bridge-Prüfungen bestanden mit isolierten künstlichen Daten. Die UI-Bridge simuliert den Host; die Paketstarts verwenden echte MCP-Prozesse. Die vorbereiteten Runtime-Archive wurden mit den erneut von nodejs.org abgerufenen offiziellen Prüfsummen abgeglichen.

Die Computersteuerung verweigerte erneut den Zugriff auf die laufende ChatGPT-/Codex-App. Claude Desktop und Claude Code waren in dieser Umgebung nicht verfügbar. Cursor heißt inzwischen Grok Build; `/opt/homebrew/bin/cursor` verweist auf die installierte Grok-Build-App. Der Versuch, deren Oberfläche zu prüfen, lief in ein Timeout; eine echte Host-Abnahme liegt nicht vor. Es gab keine neue Intel-Ausführung. Die unten aufgeführten echten Host-Abnahmen und der Claude-Setup-Timeout bleiben daher offen. Die Ergebnisse von 2026-10-13 beschreiben die damalige Umgebung und sind keine Aussage über aktuell installierte Apps.

## Claude-Setup-Diagnose — 2026-12-21

Ein isolierter Test startete das gebaute Claude-Desktop-Paket mit leerer Konfiguration und einem künstlichen Vault: `get_vault_status` und `configure_vault` lieferten `unconfigured`, die referenzierte UI-Ressource ließ sich lesen, und die explizite Verbindung des Test-Vaults ergab `ready`. Die direkten MCP-Aufrufe antworteten in diesem Lauf jeweils innerhalb weniger Millisekunden. Diese vier Prüfungen sind nun Teil der Multi-Host-Suite. Der frühere Timeout lässt sich dadurch nicht auf den MCP-Server eingrenzen; eine Ursache in der Host-Oberfläche oder damaligen Umgebung ist möglich, aber nicht bewiesen. Eine erfolgreiche echte Claude-Desktop-Abnahme ist damit nicht erbracht.

## Grok Build — frühere Prüfung, 2026-12-21

Die laufende Grok-Build-Oberfläche war bei der erneuten Sichtprüfung erreichbar; der CLI meldete Version `3.35.11` auf Apple Silicon. Der Paketimport und die Plugin-Funktionen wurden in dieser App nicht ausgeführt. Der Paketstart mit isolierten Daten bleibt ein Integrationstest außerhalb der echten Host-Oberfläche und keine Host-Abnahme.

### Historischer Stand vom 2026-10-13

Die Multi-Host-Erweiterung wurde auf `feature/multi-host-plugin` entwickelt und ist inzwischen auf dem Stand des lokalen `origin/main` enthalten. Die Entwicklungs-Manifestversion ist `0.16.1`; Zielversion nach vollständiger Abnahme bleibt `0.18.0`.

| Host | Paket | Technische Prüfung | Echte Host-Abnahme |
| --- | --- | --- | --- |
| ChatGPT/Codex Desktop | OpenAI-Plugin | Bestehende MCP-Verträge, Sidebar-/Thread-Metadaten, Einstellungen; paketinterner Start geprüft | Offen: die installierte Cache-Version ist `0.16.0`; Branch-Build nicht in der echten App geprüft. Computer Use verweigerte den Zugriff auf die Codex-App |
| Cursor | Cursor-Plugin | Standard-MCP-App-Metadaten, Skills, Paketstart und lokales Marketplace-Manifest geprüft | Offen: korrigiertes Paket wurde neu gebaut, aber nicht importiert. Cursor-UI-Steuerung lieferte `noWindowsAvailable`; ein AX-Klick ergab `AXError.invalidUIElement` |
| Claude Desktop | `.mcpb` | Offizielles Manifest-Schema und Paketstart geprüft | Installiert und aktiviert. Der Statusaufruf lief, meldete aber `unconfigured`; `configure_vault` antwortete im echten Host auch nach vier Minuten nicht. Setup und Vault-App daher nicht abgenommen |
| Claude Code | Claude-Plugin | Manifest, Skills, MCP-Paketstart geprüft | Offen: CLI nicht vorhanden |
| Weitere MCP-Clients | Generisches Paket | MCP-Paketstart geprüft | Keine pauschale UI-Zusage |

Die installierten App-Versionen wurden aus ihren Paketmetadaten gelesen: ChatGPT `26.1007.30912`, Cursor `3.24.12`, Claude `2.31226.1`. Das ist kein Funktionsnachweis.

Das Claude-Testpaket ist unter der temporären Identität `obsidian-vault-assistant-acceptance` installiert. Es verwendet ausschließlich eine separate Testkonfiguration und künstliche Notizen unter dem System-Temp-Verzeichnis. Der persönliche Vault-Pfad ist dort nicht hinterlegt. Das Testplugin nach der Abnahme aus Claude entfernen.

## Prüfgrenzen

Die bestehenden Integrationstests prüfen Einrichtung, Abbruch, fehlgeschlagene Verbindung, Ausschlüsse, Symlinks, Navigation, Suche, Lesen, Schreiben und Neustart-Persistenz. Zusätzliche Tests starten echte MCP-Prozesse und prüfen Migration, gemeinsame Einstellungen, Revisionskonflikte, konkurrierende Bearbeitung und Paketstart ohne externes Node/npm.

Die UI-Bridge-Prüfung verwendet die echte gebündelte Oberfläche und den echten MCP-Server mit einem simulierten Host. Sie prüft Initialisierung, Lesen, Vorschau, Editor und ausdrückliche Kontextübergabe. Sie ersetzt die Prüfung in ChatGPT, Cursor oder Claude nicht.

Apple-Silicon-Pakete werden auf diesem Mac ausgeführt. Intel-Artefakte werden erzeugt und statisch geprüft; die Intel-Runtime kann auf diesem Mac ohne Rosetta nicht gestartet werden (`bad CPU type in executable`). Intel-Live-Abnahme ist offen.

Eine Apple-Development-Identität ist vorhanden, jedoch keine Developer-ID-Application-Identität für öffentliche Distribution. Signierung, Notarisierung und öffentliche Installation sind offen.

## Verbindliche Host-Abnahme

Für jeden Host Installationsweg und Version festhalten, mit isolierter Konfiguration beginnen und anschließend die vorhandene gemeinsame Verbindung prüfen:

1. Installieren, Setup öffnen, nativen Ordnerdialog verwenden, abbrechen und nochmals auswählen.
2. Pfad kontrollieren, ausdrücklich verbinden und nach Host-Neustart die Verbindung wiederverwenden.
3. Ordner öffnen, Namen suchen, Notiz lesen, Vorschau anzeigen, Testnotiz ändern und wieder lesen.
4. Ausschlüsse, Punktdatei-Einstellung und Bearbeitungssperre prüfen.
5. In zwei Hosts dieselbe Verbindung verwenden und Änderungen beziehungsweise Schreibkonflikte prüfen.
6. Hell-/Dunkelmodus, Tastatur, Fokus und konkrete Fehlermeldungen prüfen.
7. In der OpenAI-Integration zusätzlich Sidebar, Thread-Tab, Host-Einstellungen, Obsidian-Deep-Link und Übergabe an den richtigen Chat prüfen. Es darf keine Übertragung ohne ausdrückliche Aktion erfolgen.

Die OpenAI-Funktionsparität ist eine verpflichtende Freigabebedingung. Nicht bestandene oder nicht durchgeführte Prüfungen bleiben offen.
