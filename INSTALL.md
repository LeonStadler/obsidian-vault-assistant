# Installation

## Bestehender Stand und lokale Testpakete

Der gesicherte Stand `c8a665e` mit Version `0.16.0` bleibt die Referenz. Der Multi-Host-Refaktor ist noch nicht veröffentlicht. Die hier erzeugten Testpakete enthalten eine eigene Runtime; der bisherige Marketplace-Stand benötigt weiterhin Node.js 18 oder neuer. Es wird keine bereits erfolgte Marketplace-Veröffentlichung vorausgesetzt.

Für die normalen Pakete gilt: **Plugin installieren → Vault auswählen → Pfad und Ausschlüsse prüfen → Verbinden**. npm, Terminalbefehle und eine separat installierte Node-Laufzeit sind bei diesen Paketen nicht erforderlich.

## Pakete für macOS

Verwende für diese Entwicklungsfassung Apple Silicon (`arm64`). Der Build erzeugt auch Intel-Artefakte, die jedoch nicht auf Intel-Hardware abgenommen sind und für die keine Unterstützung zugesagt wird. Lokal erzeugte Pakete liegen unter `dist/`.

- **ChatGPT/Codex Desktop:** OpenAI-Paket über den vom Host angebotenen lokalen Plugin-/Marketplace-Einstieg installieren. Die bestehende Plugin-Identität bleibt erhalten. Nach Installation einen neuen Chat öffnen und **Vault verbinden** wählen.
- **Cursor:** Cursor-Paket als lokales Plugin beziehungsweise über ein passendes Marketplace installieren. Es enthält Skills, MCP und die gemeinsame MCP-App. Eine separate permanente Sidebar-Erweiterung gehört nicht zum Paket.
- **Claude Desktop:** `.mcpb` in den Desktop-Erweiterungseinstellungen installieren. Ein dort ausgewählter Vault-Ordner ist nur eine Vorauswahl; erst im Vault-Setup **Verbinden** bestätigen.
- **Claude Code:** Claude-Code-Paket über dessen Plugin-System installieren. Skills und MCP-Werkzeuge sind enthalten. Bei fehlender App-Oberfläche führt der Setup-Skill durch Auswahl und ausdrückliche Bestätigung.
- **Grok Build Agents Window:** Das Grok-Paket über einen lokalen Plugin-/Marketplace-Einstieg laden und unter **Customize → Hooks** prüfen.
- **Grok Build Terminal:** Das Grok-Terminal-Paket als lokales Plugin über `--plugin-dir /PFAD/ZUM/GROK-PAKET` laden. Unter `/hooks` die geladenen Hooks prüfen. Die Agents-Window-Installation ist noch nicht abgenommen.
- **Hermes Agent:** Das Hermes-Paket als natives Plugin unter `~/.hermes/plugins/obsidian-vault-assistant/` installieren und mit `hermes plugins enable obsidian-vault-assistant` aktivieren. Den MCP-Server zusätzlich in der Hermes-Konfiguration registrieren. Die Hook-Registrierung erfolgt mit dem aktivierten Plugin.
- **Weitere MCP-Clients:** Generisches Paket entpacken und den lokalen MCP-Server konfigurieren:

```json
{
  "mcpServers": {
    "obsidianVaultFilesystem": {
      "command": "/bin/bash",
      "args": ["/ABSOLUTER/PAKETPFAD/scripts/launch-host.sh"]
    }
  }
}
```

## Installieren, aktualisieren und entfernen

Die Hosts verwalten Plugin-Code und Updates jeweils selbst. Der Vault Assistant speichert Vault-Pfad, Ausschlüsse und Einstellungen außerhalb der Plugin-Installation. Ein Plugin-Update oder das Entfernen eines Host-Pakets löscht diese gemeinsame Konfiguration nicht.

| Host | Installation | Update und Aktivierung | Entfernen |
| --- | --- | --- | --- |
| ChatGPT/Codex Desktop | Plugin Directory öffnen und das Plugin aus der eingetragenen Marketplace-Quelle installieren. Für lokale Entwicklung: `codex plugin marketplace add /ABSOLUTER/PFAD/ZUM/REPOSITORY`, danach im Plugin Directory installieren. | Bei Git-Marketplaces `codex plugin marketplace upgrade obsidian-vault-assistant` ausführen; bei lokalen Quelldateien zuerst `scripts/install-local.sh` erneut ausführen. Danach Codex neu starten und einen neuen Chat beginnen. | Plugin im Plugin Directory deinstallieren. Die Marketplace-Quelle nur entfernen, wenn du auch ihre übrigen Plugins nicht mehr brauchst. |
| Cursor | Für lokale Tests das passende `dist/obsidian-vault-assistant-cursor-darwin-<arm64-oder-x64>` Verzeichnis nach `~/.cursor/plugins/local/obsidian-vault-assistant` kopieren. Danach Cursor neu starten oder **Developer: Reload Window** ausführen. | Neue Paketdateien an denselben lokalen Plugin-Ort kopieren und Cursor neu laden. Ein Marketplace-Update ist erst verfügbar, wenn das Plugin über einen Team- oder öffentlichen Marketplace verteilt wird. | Plugin in **Customize** entfernen oder den lokalen Plugin-Ordner löschen. |
| Claude Desktop | Das passende `.mcpb` in Claude Desktop unter **Settings → Extensions** installieren. Die enthaltenen `dist/`-Pakete sind lokale Testartefakte. | Eine neuere `.mcpb` über die Extensions-Verwaltung installieren. Ein automatischer Marketplace-Updateweg ist für dieses Projekt noch nicht eingerichtet. | Extension in **Settings → Extensions** entfernen. |
| Claude Code | Das lokale Paket als Test in einer Sitzung mit `claude --plugin-dir /PFAD/ZUM/CLAUDE-CODE-PAKET` laden. Ein dauerhafter Marketplace-Weg ist noch nicht eingerichtet. | Neues Paket bauen und für eine weitere Test-Sitzung laden. Nach einer Marketplace-Installation: im `/plugin`-Fenster **Update now** wählen oder `claude plugin update <plugin>@<marketplace>` ausführen. | Bei `--plugin-dir` Sitzung beenden; für eine Marketplace-Installation über `/plugin` oder `claude plugin uninstall` entfernen. |

Die Marketplace-Veröffentlichung ist der entscheidende Schritt für einfache Updates: Codex kann seine Marketplace-Quelle aktualisieren, Cursor-Team-Marketplaces können manuell oder automatisch neu indiziert werden, und Claude Code kann Plugins aus registrierten Marketplaces aktualisieren. Diese Verteilung ist noch nicht für alle Hosts eingerichtet. Der Status je Host steht in [Host-Kompatibilität](docs/host-compatibility.md).

### Skills, Commands und Hooks

Die wiederkehrenden Abläufe sind Skills und dienen zugleich als explizite Host-Commands. In Codex kannst du **Vault verbinden**, **Wissen im Vault suchen** und **Notiz ergänzen** über die Plugin-Vorschläge starten oder direkt den passenden Skill aufrufen. Claude Code stellt Plugin-Skills als `/obsidian-vault-assistant:<skill>` bereit; Cursor zeigt unterstützte Skills im Customize-/Agent-Ablauf. Die MCP-Werkzeuge übernehmen anschließend Lesen, Suche und Schreiben mit denselben Vault-Regeln.

Die unterstützten Coding-Harnesses erhalten den Dokumentations-Hook mit dem Plugin. Codex verlangt eine Vertrauensprüfung. Die Host-spezifische Aktivierung, Projektregeln und Grenzen stehen in [Dokumentations-Hook](docs/documentation-hook.md). Vault-Zugriffe bleiben an den Auftrag und die gespeicherten Berechtigungen gebunden.

Der lokale Entwicklungsinstaller `scripts/install-local.sh` ist ein wiederholbarer Installations-/Synchronisationsschritt für Codex: zuerst prüft er, ob die benötigten Runtime-Bundles vorhanden sind, erst danach ersetzt er die installierte Quellkopie. Er ist kein Installer für die veröffentlichten Pakete und benötigt Node.js.

Die tatsächlichen Installationsdialoge und UI-Funktionen werden pro Host abgenommen. Der aktuelle Prüfstand steht ausschließlich in [Host-Kompatibilität](docs/host-compatibility.md). Lokale Testpakete sind nicht signiert/notarisiert und noch nicht für öffentliche Verteilung freigegeben.

## Eine gemeinsame Vault-Verbindung

Alle lokalen Hosts verwenden `~/Library/Application Support/Obsidian Vault Assistant/`. Vorhandene Codex-Einstellungen werden einmalig übernommen, sofern dort noch keine gemeinsame Konfiguration liegt. Die ursprünglichen Dateien bleiben erhalten. Abweichende Altkonfigurationen ersetzen die gemeinsame Verbindung nicht automatisch.

Zum Ändern des Vaults **Vault verwalten** beziehungsweise **Einstellungen** öffnen. Auswahl und Bestätigung sind getrennt. Abbruch oder fehlgeschlagene Verbindung erhalten den bisherigen Vault. Updates und die Deinstallation einzelner Host-Pakete löschen weder Vault-Dateien noch die gemeinsame Konfiguration.

## Lokale Entwicklung

Node.js und npm werden nur für die Entwicklung aus dem Repository benötigt; empfohlen ist dieselbe Node-LTS-Version wie im Paketbuild.

```bash
npm ci
npm run check
npm run prepare:runtime
npm run build:packages
npm run check:packages
npm test
npm run test:multi-host
npm run test:ui
```

`prepare:runtime` lädt die festgelegten macOS-Runtimes mit Prüfsummenprüfung. `build:packages` benötigt diese Dateien, lädt beim Host-Start nichts nach und erzeugt alle acht Host-Profile für beide Architekturen.

`scripts/install-local.sh` registriert weiterhin eine Quellinstallation für OpenAI-Entwicklung. `scripts/configure-vault.sh --select` ist die optionale CLI-Einrichtung über dieselbe Speicher-/Validierungslogik. Für automatisierte Tests ein separates `VAULT_MCP_CONFIG_DIR` setzen. Die reale Konfiguration darf nicht für Erstinstallations-Tests verwendet werden. `node scripts/prepare-host-acceptance.mjs` erstellt getrennte Claude-/Cursor-Testpakete, eine gemeinsame isolierte Konfiguration und ausschließlich künstliche Testnotizen.

## Fehlerbehebung

- **Werkzeuge fehlen nach Installation/Update:** Plugin-Aktivierung prüfen, Host neu starten und einen neuen Chat beginnen.
- **Ein Quellcheckout verlangt Node:** Ein reguläres Paket verwenden oder die Entwicklungs-Laufzeit installieren.
- **Unvollständiges Paket:** Neu erstellen oder installieren; keine Abhängigkeiten beim ersten Start nachinstallieren.
- **Vault nicht zugänglich:** Pfad und Rechte prüfen oder über das Setup ausdrücklich neu verbinden.
- **Konfiguration inzwischen geändert:** Aktuellen Zustand laden und Änderung erneut bestätigen.
- **Notizkonflikt:** Entwurf behalten, aktuelle Notiz laden und die Änderungen bewusst übernehmen.
- **Keine Chat-Übergabe:** Der Host bietet diese Fähigkeit nicht an; Lesen und Bearbeiten bleiben nutzbar.

Architektur und Speicher-/Sperrverhalten: [Architektur](docs/architecture.md).
