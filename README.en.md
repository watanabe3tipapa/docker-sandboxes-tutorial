# Docker Sandboxes Tutorial

[![GitHub Pages](https://img.shields.io/github/actions/workflow/status/watanabe3tipapa/docker-sandboxes-tutorial/publish.yml?branch=main&label=GitHub%20Pages)](https://github.com/watanabe3tipapa/docker-sandboxes-tutorial/actions/workflows/publish.yml)
[![License: MIT](https://img.shields.io/github/license/watanabe3tipapa/docker-sandboxes-tutorial)](LICENSE)
[![Quarto 1.11+](https://img.shields.io/badge/Quarto-1.11%2B-0869c7?logo=quarto&logoColor=white)](https://quarto.org/)
[![Docker Sandboxes sbx v0.57 tested](https://img.shields.io/badge/Docker%20Sandboxes-sbx%20v0.57%20tested-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/sandboxes/)
[![Last commit](https://img.shields.io/github/last-commit/watanabe3tipapa/docker-sandboxes-tutorial)](https://github.com/watanabe3tipapa/docker-sandboxes-tutorial/commits/main)

Learn how to run coding agents safely in isolated sandboxes, step by step — Japanese edition.

[日本語版 README](README.md) | **English**

- Site: https://watanabe3tipapa.github.io/docker-sandboxes-tutorial/
- Repository: https://github.com/watanabe3tipapa/docker-sandboxes-tutorial

> The tutorial site itself is published in Japanese. This English README summarizes the project for international readers; the chapter content follows the official [Docker Sandboxes documentation](https://docs.docker.com/sandboxes/).

## What you will learn

- Docker Sandboxes fundamentals (microVMs and agent isolation)
- Starting, stopping, and managing local sandboxes
- Workspaces: sharing, persistence, and clone mode
- The `sbx` CLI in practice
- Choosing between local and cloud execution (including the web console)
- Docker AI Models and connecting your own model provider
- Credentials, secrets, and network access control
- The security model and organization governance
- Kits, templates, and the API / SDKs (Go, TypeScript, and REST)

## Requirements

- Browsing: a modern web browser
- Preview / build: Quarto CLI 1.11 or later
- Running the examples: the `sbx` CLI and a Docker account (Docker Desktop / Engine is not required)

## Local preview

```bash
quarto preview
```

## Build

```bash
quarto render
```

## How publishing works

Pushing to the `main` branch triggers GitHub Actions, which runs `quarto render` and deploys the result to GitHub Pages automatically (see `.github/workflows/publish.yml`).

## License

MIT License
