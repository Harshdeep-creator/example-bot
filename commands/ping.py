DESCRIPTION = "Check if the bot is alive"


async def handle(message: dict, bot) -> None:
    await bot.reply(message, "pong")
