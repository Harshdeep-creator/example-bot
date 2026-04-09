DESCRIPTION = "Show available commands"


async def handle(message: dict, bot) -> None:
    lines = ["Hi! I'm the workshop bot. Here's what I can do:\n"]
    for name, module in sorted(bot.commands.items()):
        desc = getattr(module, "DESCRIPTION", "No description")
        lines.append(f"  /{name} — {desc}")
    lines.append("\nWant to add your own command? Open a PR!")
    await bot.reply(message, "\n".join(lines))
