# Umigame Discord Bot

ウミガメのスープ / カメオくん問題を Discord 上で出題・進行できるシンプルな Bot です。

## 機能

- 問題の追加 (`/add_problem`)
- 問題の一覧 (`/list_problems`)
- ランダム出題 (`/start_game`)
- 回答表示 (`/reveal_answer`)
- 現在のお題確認 (`/current_game`)

## セットアップ

1. Python 3.10 以上を用意
2. 依存をインストール

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. `.env` を作成

```env
DISCORD_BOT_TOKEN=your_bot_token_here
```

4. Bot を起動

```bash
python bot.py
```

## 使い方

- `/add_problem question:... answer:...`
- `/start_game` でランダム出題
- 参加者は通常チャットで Yes/No 質問や回答
- 司会者は `/reveal_answer` で解答公開

## 補足

- 問題データは `problems.json` に保存されます。
- 初回起動時はサンプル問題が自動生成されます。
