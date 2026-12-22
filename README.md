# Docker Sandboxes Tutorial

[![GitHub Pages](https://img.shields.io/github/actions/workflow/status/watanabe3tipapa/docker-sandboxes-tutorial/publish.yml?branch=main&label=GitHub%20Pages)](https://github.com/watanabe3tipapa/docker-sandboxes-tutorial/actions/workflows/publish.yml)
[![License: MIT](https://img.shields.io/github/license/watanabe3tipapa/docker-sandboxes-tutorial)](LICENSE)
[![Quarto 1.11+](https://img.shields.io/badge/Quarto-1.11%2B-0869c7?logo=quarto&logoColor=white)](https://quarto.org/)
[![Docker Sandboxes sbx v0.57 tested](https://img.shields.io/badge/Docker%20Sandboxes-sbx%20v0.57%20tested-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/sandboxes/)
[![Last commit](https://img.shields.io/github/last-commit/watanabe3tipapa/docker-sandboxes-tutorial)](https://github.com/watanabe3tipapa/docker-sandboxes-tutorial/commits/main)

Docker Sandboxes の日本語入門サイト。Quarto 製、GitHub Pages で公開。

**日本語版** | [English](README.en.md)

- サイト: https://watanabe3tipapa.github.io/docker-sandboxes-tutorial/
- リポジトリ: https://github.com/watanabe3tipapa/docker-sandboxes-tutorial

## このサイトで学べること

- Docker Sandboxes の基本概念（microVM、エージェント隔離）
- ローカル sandbox の起動・停止・管理
- ワークスペースとファイルの共有・永続化
- CLI（`sbx`）の使い方
- ローカル実行とクラウド実行の使い分け
- Docker AI Models と外部モデルプロバイダーの接続
- 認証情報・シークレット・ネットワークアクセスの制御
- セキュリティモデルとガバナンス
- Kits と API / SDK の活用

## 必要なもの

- 閲覧: モダンブラウザ
- プレビュー・ビルド: Quarto CLI 1.11 以降
- 実行: `sbx` CLI と Docker アカウント（Docker Desktop / Engine は必須ではありません）

## ローカルでプレビュー

```bash
quarto preview
```

## ビルド

```bash
quarto render
```

## 公開の仕組み

`main` ブランチへの push をトリガーに、GitHub Actions が `quarto render` を実行し、GitHub Pages へ自動デプロイします。

## ライセンス

MIT License
