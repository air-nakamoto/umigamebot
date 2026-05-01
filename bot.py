import json
import os
import random
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List, Optional

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv


DATA_FILE = Path("problems.json")


@dataclass
class SoupProblem:
    question: str
    answer: str


class ProblemStore:
    def __init__(self, data_file: Path):
        self.data_file = data_file
        self.problems: List[SoupProblem] = []
        self._load()

    def _load(self) -> None:
        if not self.data_file.exists():
            self.problems = [
                SoupProblem(
                    question="男はレストランでスープを一口飲み、勘定を済ませて店を出た後、自殺した。なぜ？",
                    answer="男はかつて遭難して『人肉のスープ』を飲んだ経験があり、今回のスープと味が違うことで当時の真相に気づいたから。",
                ),
                SoupProblem(
                    question="女は毎日エレベーターで10階まで行きたいが、雨の日だけ目的の階まで行ける。なぜ？",
                    answer="女は背が低く、晴れの日は高い階のボタンに届かない。雨の日は傘で押せるから。",
                ),
            ]
            self._save()
            return

        raw = json.loads(self.data_file.read_text(encoding="utf-8"))
        self.problems = [SoupProblem(**p) for p in raw]

    def _save(self) -> None:
        raw = [asdict(p) for p in self.problems]
        self.data_file.write_text(
            json.dumps(raw, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    def add(self, question: str, answer: str) -> None:
        self.problems.append(SoupProblem(question=question, answer=answer))
        self._save()

    def list_all(self) -> List[SoupProblem]:
        return self.problems

    def random_one(self) -> Optional[SoupProblem]:
        if not self.problems:
            return None
        return random.choice(self.problems)


class SoupBot(commands.Bot):
    def __init__(self, store: ProblemStore):
        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix="!", intents=intents)
        self.store = store
        self.current_games: Dict[int, SoupProblem] = {}

    async def setup_hook(self) -> None:
        await self.tree.sync()


load_dotenv()
TOKEN = os.getenv("DISCORD_BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("DISCORD_BOT_TOKEN が設定されていません。 .env を確認してください。")

store = ProblemStore(DATA_FILE)
bot = SoupBot(store)


@bot.tree.command(name="add_problem", description="新しいウミガメ問題を追加します")
@app_commands.describe(question="問題文", answer="解答")
async def add_problem(interaction: discord.Interaction, question: str, answer: str):
    store.add(question, answer)
    await interaction.response.send_message("問題を追加しました。", ephemeral=True)


@bot.tree.command(name="list_problems", description="登録済み問題を一覧表示します")
async def list_problems(interaction: discord.Interaction):
    problems = store.list_all()
    if not problems:
        await interaction.response.send_message("問題が登録されていません。")
        return

    lines = [f"{idx+1}. {p.question}" for idx, p in enumerate(problems)]
    text = "\n".join(lines)
    if len(text) > 1900:
        text = text[:1900] + "\n...（省略）"
    await interaction.response.send_message(text)


@bot.tree.command(name="start_game", description="ランダムな問題でゲームを開始します")
async def start_game(interaction: discord.Interaction):
    problem = store.random_one()
    if not problem:
        await interaction.response.send_message("問題が登録されていません。先に /add_problem してください。")
        return

    guild_id = interaction.guild_id
    if guild_id is None:
        await interaction.response.send_message("このコマンドはサーバー内で使ってください。")
        return

    bot.current_games[guild_id] = problem
    await interaction.response.send_message(
        f"🎉 ウミガメのスープを開始します！\n\n**問題**: {problem.question}\n\nYes/Noで答えられる質問をしてください。"
    )


@bot.tree.command(name="current_game", description="現在出題中の問題を表示します")
async def current_game(interaction: discord.Interaction):
    guild_id = interaction.guild_id
    if guild_id is None:
        await interaction.response.send_message("このコマンドはサーバー内で使ってください。")
        return

    problem = bot.current_games.get(guild_id)
    if not problem:
        await interaction.response.send_message("現在進行中の問題はありません。/start_game で開始してください。")
        return

    await interaction.response.send_message(f"現在の問題:\n**{problem.question}**")


@bot.tree.command(name="reveal_answer", description="現在の問題の解答を表示します")
async def reveal_answer(interaction: discord.Interaction):
    guild_id = interaction.guild_id
    if guild_id is None:
        await interaction.response.send_message("このコマンドはサーバー内で使ってください。")
        return

    problem = bot.current_games.get(guild_id)
    if not problem:
        await interaction.response.send_message("現在進行中の問題はありません。")
        return

    await interaction.response.send_message(f"✅ 解答: {problem.answer}")
    del bot.current_games[guild_id]


if __name__ == "__main__":
    bot.run(TOKEN)
