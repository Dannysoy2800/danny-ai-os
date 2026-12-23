# Danny AI OS

> A small, modular Python foundation for building personal AI and workflow automation experiments.

[![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![LangGraph](https://img.shields.io/badge/LangGraph-powered-purple)](https://github.com/langchain-ai/langgraph)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE.md)

## What it does

The current runnable core accepts a message, passes it through a LangGraph workflow, and returns it unchanged through the `manager` node.

An optional Telegram bot integration can send text messages to an OpenAI Responses API model.

## Quick start

Python 3.11 or 3.12 is recommended.

```bash
git clone https://github.com/Dannysoy2800/danny-ai-os.git
cd danny-ai-os

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
pip install -r requirements-dev.txt

python app.py --message "Build a practical AI workflow"
python -m pytest -v
```

## Optional Telegram integration

1. Copy the environment template:

   ```bash
   cp .env.example .env
   ```

2. Add a Telegram bot token and OpenAI API key to `.env`.
3. Start the bot:

   ```bash
   python bot.py
   ```

Never commit `.env` or real API keys.

## Project structure

```text
agents/       Agent implementations and templates
system/       Operating principles and system prompts
workflows/    Workflow definitions
policies/     Memory and tool policies
tests/        Automated tests
app.py        LangGraph application entry point
bot.py        Optional Telegram OpenAI bot
```

## Development

```bash
make test
make lint
make check-format
make run
```

## Roadmap

- Add meaningful agent roles instead of placeholder implementations
- Add typed workflow state and orchestration
- Add memory with explicit retention and deletion rules
- Add tool integrations behind the existing policy boundary
- Add an end-to-end bot test using a mocked OpenAI client
- Add a working demo and short architecture diagram

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting changes.

## License

Licensed under the [MIT License](LICENSE.md).