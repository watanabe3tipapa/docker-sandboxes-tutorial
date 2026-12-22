#!/usr/bin/env bash
# ネットワークポリシーの設定例（第9〜10章で解説）
#
# sbx には「ポリシーを記述するYAMLファイル」形式はなく、ルールは
# `sbx policy` コマンドで登録します（あなたは `sbx policy ls` で確認します）。
# 以下は dry-run ではなく実際にルールを登録するコマンドです。
# 実行する前に sbx policy ls で現在の状態を確認してください。
set -euo pipefail

# 1) グローバルな初期ポリシーを balanced（開発に一般的な宛先を許可）に初期化
#    代替: allow-all（全許可）/ deny-all（全拒否から個別許可）
sbx policy init balanced

# 2) 社内サービスへのアクセスを1ツール（このsandbox）に追加許可
#    明示的な deny は allow より優先します
sbx policy allow network api.example.com:443

# 3) 特定の外部ホストを明示的に拒否
sbx policy deny network "*.internal.example.com"

# 確認: 現在のルール一覧
sbx policy ls

# 取り消したい場合:
# sbx policy rm network --id <RULE_ID>
# 全て初期化してやり直す場合:
# sbx policy reset
