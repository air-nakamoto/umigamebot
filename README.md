# Umigame Discord Bot（超入門ガイド）

「ウミガメのスープ（カメオくん問題）」を Discord サーバーで遊ぶための Bot です。  
このREADMEは **初心者向け** に、最初から順番に説明します。

---

## 1. まず何ができるの？

このBotでできること：

- 問題を追加する
- 問題を一覧で見る
- ランダムで1問出す
- 今出題中の問題を確認する
- 正解を公開して1ゲーム終了する

使うコマンド（Discordの `/` コマンド）

- `/add_problem`
- `/list_problems`
- `/start_game`
- `/current_game`
- `/reveal_answer`

---

## 2. 事前に必要なもの

- Discord アカウント
- Bot を入れたいDiscordサーバー（管理者権限があること）
- PC（Windows / Mac / Linux）
- Python 3.10 以上

---

## 3. Discord Developer PortalでBotトークンを作る

1. Discord Developer Portal を開く
2. 「New Application」で新規アプリ作成
3. 左メニュー「Bot」→「Add Bot」
4. 「Reset Token」または「Copy Token」でトークンを取得
5. このトークンは絶対に他人に見せない

### Privileged Gateway Intents の設定

このBotはメッセージ内容アクセスを有効化して使います。

- Bot設定画面で **Message Content Intent** を ON にしてください。

---

## 4. Botをサーバーに招待する

1. 左メニュー「OAuth2」→「URL Generator」
2. Scopes は `bot` と `applications.commands` をチェック
3. Bot Permissions は最低限以下をチェック
   - Send Messages
   - Read Message History
   - Use Slash Commands
4. 生成されたURLを開いて、対象サーバーに招待

---

## 5. このプロジェクトを起動する

プロジェクトフォルダで以下を実行します。

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> Windows (PowerShell) の場合は `source .venv/bin/activate` の代わりに:
>
> ```powershell
> .\.venv\Scripts\Activate.ps1
> ```

### `.env` ファイルを作成

プロジェクト直下に `.env` を作り、以下を記入：

```env
DISCORD_BOT_TOKEN=ここにあなたのBotトークン
```

### 起動

```bash
python bot.py
```

ログにエラーが出なければ起動OKです。

---

## 6. Discord上での使い方（最短手順）

1. サーバーの任意チャンネルで `/start_game` を実行
2. Botが問題を1問出題
3. 参加者が質問・推理
4. 司会者が `/reveal_answer` で答え合わせ

### 問題を追加したいとき

`/add_problem` を実行し、以下を入力

- `question`: 問題文
- `answer`: 解答

### 登録済み問題を見たいとき

- `/list_problems`

### 今の問題を確認したいとき

- `/current_game`

---

## 7. よくあるつまずき

### Q. `/` コマンドが出てこない

- Botを再招待（`applications.commands` が必要）
- Bot起動直後は反映に少し時間がかかることがある

### Q. `DISCORD_BOT_TOKEN が設定されていません` と出る

- `.env` のファイル名が正しいか確認
- `DISCORD_BOT_TOKEN=` の右側に値が入っているか確認

### Q. 問題が消えた

- 問題データは `problems.json` に保存されます
- ファイルを削除すると初期サンプル問題に戻ります

---

## 8. 補足

- 初回起動時はサンプル問題が2つ自動生成されます。
- 出題中の状態はサーバーごと（guildごと）に管理されます。
