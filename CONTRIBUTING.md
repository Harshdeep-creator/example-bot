# Contributing

## Adding a command

1. Fork the repo and clone it
2. Create a new file in `commands/`:

```python
# commands/yourcommand.py

DESCRIPTION = "What your command does"


async def handle(message: dict, bot) -> None:
    await bot.reply(message, "your response here")
```

3. Test it locally: `uv run --env-file .env bot.py`
4. Push your branch and open a PR

That's it. The bot discovers new commands automatically — no wiring needed.

## Commit messages

We care about clean Git history. Each commit message should tell a story
that helps future readers understand what changed and why.

### Format

```
<scope>: <concise subject line>

<brief overview of what changed>

<context and reasoning — why this change, not just what>
```

### Rules

- **Subject line**: scope-prefixed, imperative mood ("add", "fix", "teach"),
  lowercase after the colon
- **Body**: start with what changed, then explain why. Use prose, not bullet
  lists. Separate paragraphs with blank lines.
- **Imperative mood**: write "add feature" not "added feature" or "adds
  feature". The subject line should complete the sentence "this commit will ..."
- **Scope examples**: `commands`, `bot`, `docs`, `tooling`

### Example

```
bot: teach polling loop to handle network errors

Wrap the getUpdates call in a try/except so that transient network
failures (Wi-Fi drops, DNS hiccups) don't crash the bot. On error,
log the traceback and retry after a short delay.

Previously a single failed HTTP request would terminate the entire
polling loop, requiring a manual restart.
```

## Pull requests

- Keep PRs small and focused — one feature or fix per PR
- Make sure your code runs (`uv run bot.py` starts without errors)
- PR title follows the same style as commit subject lines
