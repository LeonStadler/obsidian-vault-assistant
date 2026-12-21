# Publication readiness

This document describes the current release paths and outstanding acceptance, not an assertion that any public listing exists.

## Vault Assistant

The public source repository is MIT-licensed. The repository marketplace is distinct from the OpenAI public directory. The macOS multi-host artifacts are test builds, marked `publicationReady: false`. Complete the relevant host-specific checks in [host compatibility](host-compatibility.md), including clean installation, upgrade and removal, before claiming support. Apple Silicon can be released independently; do not claim Intel support without an appropriate Intel or translated-runtime test. Review signing and notarization requirements for the actual distribution format before distributing macOS artifacts.

The lowest-overhead distribution path is the existing public source repository and its Git-backed marketplace for technically capable testers, with explicit development status and prerequisites. This is separate from OpenAI's public directory and its partner approval. A public repository alone does not establish that the current packages have been accepted in any host. A security contact and contribution guidance are useful project practices, not assertions that these specific files are a legal requirement. Publishing a release or a marketplace listing is a separate action from maintaining the source.

OpenAI's public directory is not the current distribution target. Its separate [desktop-only submission process](https://developers.openai.com/plugins/deploy/desktop-only) would require partner eligibility, allowlisting and review before a local MCP plugin could be published there.

The [official Obsidian plugin](https://github.com/obsidianmd/obsidian-skills) provides skills for Obsidian formats and its CLI. This assistant additionally provides a local scoped MCP server, host UI and vault workflows. The CLI has its own access behavior and must not be used to circumvent the assistant's saved scope or editing preference.

## Obsidian companion

`obsidian-plugin/` is an optional desktop companion with its own version and manual installation instructions. It is not currently packaged for an Obsidian Community listing. Before submission, decide the release repository and migration for existing installations: the [Obsidian submission requirements](https://docs.obsidian.md/Plugins/Releasing/Submit%20your%20plugin) require a root manifest, a plugin ID without `obsidian`, and a GitHub release whose tag matches the manifest version and contains the required assets. Changing an installed plugin's ID can require a separate installation and must be planned and tested.

## Verification

The repository CI workflow is configured to exercise checks and isolated synthetic-vault integration tests on macOS; it has not yet been verified on GitHub. A passing run validates the tested code and packages only; it is not evidence of marketplace approval, signed distribution or acceptance in a real host.
