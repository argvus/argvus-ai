---
title: インストール
description: argvus-ai をインストールし、各エージェントがどのように提供されるかを理解する。
---
## パッケージをインストールする

ARGVUS リポジトリが設定されている Arch Linux では、argvus-ai が公開され次第、次のようにします:

```sh
sudo pacman -S argvus-ai
```
未公開のローカルビルドの場合、`argvus-ai` ソースリポジトリで `make validate` と `make build` を実行し、その後 `argvus-ai` から得られた `.pkg.tar.zst` を  `build/dist/` `sudo pacman -U /path/to/package.pkg.tar.zst` でインストールしてください。Pacman はマスター `argvus` パッケージを含む依存関係を解決できる必要があります。

このパッケージには `argvus`、`argvus-ferret`、`bash`、`kitty`、`jq`、`curl`、`opencode`、`openai-codex`、`qwen-code`、`gemini-cli` が必要です。

## デスクトップ統合

更新された `argvus-hyprland` と `argvus-shell` パッケージを使用してください。Hyprland は `argvus-ai` によって提供されるオプションの Lua モジュールをロードします。統合の Pacman フックは、インストールまたは削除後に標準のシステム設定を更新します。カスタムルート設定や自動再読み込み無効化の場合は、明示的な再読み込みが必要になる可能性があります。既存の個人用ショートカットの上書きは引き続き優先されます。

更新された`argvus-appearance`プロジェクターはタスクバー モジュールを保持し、**コントロールセンター > 外観 > タスクバー > アイコン > オプションモジュール > AI エージェント**を尊重します。このオプションはデフォルトで有効になっています。変更後は**適用**をクリックしてください。有効化してもエージェントはインストールされません。

## Claude Code の初回利用

Claude Code は、初回選択時に Anthropic 公式インストーラー（`https://claude.ai/install.sh`）を使ってインストールされます。現在のユーザーとして実行され、ネイティブ実行ファイルを `~/.local/bin/claude` に配置します。パッケージのインストール、状態確認、セレクターのキャンセルではダウンロードされません。

## 削除

```sh
sudo pacman -R argvus-ai
```
ユーザー所有のエージェントデータ、設定、認証情報は保持されます。

ARGVUS AI パッケージは、パッケージのインストール時に外部エージェントをインストールしません。 Hermes、Cursor CLI、および Kimi は初回起動時にインストールされます。ユーザーデータはパッケージの外に残ります。削除手順については、使用ガイドを参照してください。

Arch Extra の `gemini-cli` は `argvus-ai` の依存関係としてインストールされます。npm による個別インストールは不要です。
