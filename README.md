# Docker Sandboxes Tutorial

Docker Sandboxes の日本語入門サイト。Quarto 製、GitHub Pages で公開。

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
