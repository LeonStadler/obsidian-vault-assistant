# Contributing

The repository contains a local MCP server, host-specific packages, skills and an optional Obsidian companion. See [INSTALL.md](INSTALL.md) and [host compatibility](docs/host-compatibility.md) before choosing a host or reporting a platform issue.

Use a separate test vault containing only artificial data. Never include personal notes, credentials, vault paths or configuration in issues, logs, screenshots or pull requests. Report security issues through [SECURITY.md](SECURITY.md).

For development on macOS, install Node.js and npm in your project environment, then run:

```bash
npm ci
npm run check
npm test
npm run prepare:runtime
npm run build:packages
npm run check:packages
npm run test:multi-host
npm run test:ui
```

The package and multi-host checks need the prepared runtime for both macOS architectures. These automated checks do not replace the real-host acceptance in [host compatibility](docs/host-compatibility.md). Describe the environment, commands and results when contributing a change. Do not claim a host was verified solely because its package built.
