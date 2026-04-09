DESCRIPTION = "Learn about this bot"


async def handle(message: dict, bot) -> None:
    await bot.reply(
        message,
        "I'm a workshop bot built for learning Git workflows.\n"
        "\n"
        "Each slash command lives in its own file under commands/.\n"
        "To contribute, fork the repo, add your command, and open a PR!",
    )
