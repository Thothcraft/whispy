# `aiagent.handler.cli`

<small>`aiagent/handler/cli.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/aiagent/handler/cli.py)</small>

AI Agent Command Line Interface

This module provides a professional CLI for the AI agent, allowing users to interact with the agent from the terminal.

Usage examples:
    python -m aiagent.cli "What is the capital of France?"
    python -m aiagent.cli --file webpage.txt "Summarize this webpage"
    python -m aiagent.cli --html page.html "Analyze this HTML page"
    python -m aiagent.cli --json "Tell me about my profile"

**`MODULE_PATH`** = `os.path.dirname(os.path.abspath(__file__))`

**`BOT_PATH`** = `os.path.dirname(MODULE_PATH)`

**`DATA_PATH`** = `os.path.join(BOT_PATH, 'data')`


## Functions

### `setup_logging(verbose: bool = False) -> None`

### `read_file_content(filepath: str) -> Optional[str]`

### `main()`
