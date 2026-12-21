# Privacy Policy

**Last updated:** 2026-12-21

This privacy policy describes the `obsidian-vault-assistant` plugin and how it handles data when you use it.

## 1. License and scope

The plugin code is licensed under the MIT License in [LICENSE](../../LICENSE).
This page explains the expected data handling for the plugin distribution and its documentation.

## 2. Local operation

The plugin is designed to run locally on your machine.

By default, it:

- reads only the vault directories you configure
- does not independently upload vault content to a separate plugin-operated server
- does not store your vault content in a remote database

## 3. Data that may be processed

Depending on how you use the plugin, it may process:

- note content
- note titles and file names
- wikilinks and internal paths
- vault metadata
- prompts and instructions you enter
- generated summaries or suggested edits

## 4. External services

When a host invokes the MCP tools, returned vault content becomes available to that host and may enter the conversation and be processed by its configured model provider. The host and provider determine how they process and retain that data under their own terms and policies; this project cannot guarantee their practices. Local filesystem access does not imply local model processing. The optional Obsidian companion passes a selected passage to Codex in a deep link for preview; the user must confirm before the preview is sent to the conversation. The plugin does not independently upload vault files to a separate plugin-operated server or create a remote vault database. Development package preparation downloads Node.js runtimes and checksums from nodejs.org; this is separate from vault access and does not send note contents.

## 5. Your responsibility

You are responsible for:

- the vaults you connect
- the data you choose to process
- the services you choose to enable
- reviewing changes before applying them

## 6. No guarantee

No software can guarantee complete security. Use the plugin only in environments you control and only with data you are allowed to process.

## 7. Contact

Questions about this repository can be sent to `contact@leon-stadler.com`.
