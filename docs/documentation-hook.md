# Dokumentations-Hooks in den Hosts

Die Plugin-Pakete enthalten die Hook-Definitionen. Nach der Installation lädt der jeweilige Host sie zusammen mit dem Plugin. Eine zusätzliche Einrichtung in jedem Git-Projekt ist nicht erforderlich. Die Vertrauens- und Aktivierungsregeln des Hosts gelten weiterhin.

## Installation und Aktivierung

| Host | Einrichtung |
| --- | --- |
| Codex | Plugin über den Marketplace installieren, `/hooks` öffnen und die beiden Hook-Definitionen prüfen und als vertrauenswürdig markieren. Einen neuen Thread starten. |
| Claude Code | Plugin über den Claude-Code-Marketplace installieren und den Plugin-Status prüfen. Hooks werden aus dem Plugin geladen. |
| Cursor | Plugin installieren, Customize → Hooks prüfen und das Fenster neu laden. Einstellungen für Drittanbieter-Plugins können Hooks einschränken. |
| Grok Build Terminal | Das Grok-Paket als Plugin installieren und unter `/hooks` prüfen. Es verwendet die Claude-Code-kompatiblen Ereignisse. |
| Grok Build Agents Window | Verwendet ein anderes Hook-Format. Das Grok-Agents-Window-Paket lädt `hooks/grok.json` über sein Plugin-Manifest. Die Installation im Agents Window ist noch nicht geprüft. |
| Hermes Agent | Das native Paket mit `plugin.yaml` und `__init__.py` installieren und über `hermes plugins enable obsidian-vault-assistant` aktivieren. Der Hook wird über `pre_verify` registriert. Den Vault-MCP bei Bedarf separat über Hermes konfigurieren. |

Die lokalen Pakete sind Testartefakte. Die tatsächliche Anzeige und Ausführung in den jeweiligen Hosts muss nach Installation geprüft werden. Der ChatGPT-/Codex-MCP- und UI-Umfang bleibt erhalten. Claude Desktop hat keinen Claude-Code-Lifecycle-Hook.

## Verhalten

Codex und Claude Code erfassen relevante Dateien bei `UserPromptSubmit` und prüfen sie bei `Stop`. Cursor und das Grok Agents Window verwenden die entsprechenden Ereignisse `beforeSubmitPrompt` und `stop`. Hermes erhält die geänderten Pfade am Prüfpunkt `pre_verify`.

Bei wesentlichen Änderungen wird der Agent einmal an den vorhandenen Skill `project-documentation` erinnert. Er prüft die kanonischen Notizen und berücksichtigt Auftrag und Vault-Berechtigungen. Bei fehlendem Zugriff oder unklarer Zuordnung meldet er die offene Dokumentation. Der Hook schreibt selbst keine Vault-Dateien.

Die Regeln in `hooks/rules.json` erkennen Skills, Schnittstellen, Einstellungen, Installation, Projektmetadaten und Architektur. Die Erkennung erfolgt anhand von Pfaden und Prüfsummen und kann auch interne Änderungen in passenden Dateien erfassen. Unveränderte Altänderungen und reine Leseaufgaben lösen keine Erinnerung aus. Änderungen außerhalb des Git-Arbeitsbaums werden bei den dateibasierten Hooks nicht erfasst.

Für ein einzelnes Projekt kann `.obsidian-vault-assistant.json` im Git-Stamm die Einstellung `{"documentationHook": false}` enthalten. Mit einem `rules`-Objekt lassen sich die Kategorien und Pfadmuster anpassen. `*` erfasst auch Verzeichnistrenner. Die Host-Einstellungen können Hooks ebenfalls deaktivieren.

## Technische Einbindung

Codex und Claude Code laden ihre Hook-Dateien über das jeweilige Manifest. Cursor verwendet die Cursor-Definition. Grok Build nutzt je nach Paket die Agents-Window- oder die Claude-Code-kompatible Terminal-Definition. Hermes registriert einen Python-Callback. Hook-Skripte verwenden die gebündelte Node-Laufzeit in den Host-Paketen; ein Entwicklungscheckout benötigt Node.js auf dem PATH.

Die dateibasierten Hooks speichern vorübergehend nur Dateipfade und Prüfsummen im lokalen temporären Verzeichnis. Sie übertragen keine Quelltexte und keine Chatverläufe. Bei parallelen Sitzungen wird nach Sitzungs-ID getrennt. Fehlt diese ID, meldet der Hook einen Fehler.

## Prüfung

```bash
npm run test:documentation-hook
```

Der Integrationstest verwendet ein temporäres Git-Repository und simulierte Host-Ereignisse. Für die Abnahme den Hook im jeweiligen Host prüfen, eine relevante Datei ändern und die einmalige Erinnerung sowie den Dokumentationsablauf beobachten. Bei reinen Leseaufgaben und deaktiviertem Hook darf keine Erinnerung erscheinen.

Referenzen sind die [Codex-Hooks](https://learn.chatgpt.com/docs/hooks), [Claude-Code-Hooks](https://code.claude.com/docs/en/hooks), [Grok-Agents-Window-Hooks](https://docs.grok.com/build/agents-window/hooks), [Grok-Terminal-Hooks](https://docs.grok.com/build/features/hooks) und [Hermes-Hooks](https://hermesagent.com/docs/user-guide/features/hooks).
