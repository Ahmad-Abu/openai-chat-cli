# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a simple Python CLI tool for interactive chat with OpenAI models. The repository contains a single executable Python script (`openai_chat.py`) that provides both interactive and single-message modes for communicating with GPT models.

## Architecture

The codebase consists of:
- `openai_chat.py` - Main executable script containing the `OpenAIChatCLI` class and CLI logic
- `requirements.txt` - Single dependency: `openai>=1.12.0`
- `README_openai_chat.md` - User documentation

Key components in `openai_chat.py`:
- `OpenAIChatCLI` class (lines 12-79): Manages OpenAI client, conversation history, and API interactions
- `interactive_mode()` function (lines 81-138): Handles interactive chat loop with special commands
- `single_message_mode()` function (lines 140-143): Handles one-shot messages
- `main()` function (lines 145-187): Argument parsing and mode selection

## Development Commands

### Setup
```bash
pip install -r requirements.txt
```

### Run Interactive Mode
```bash
python openai_chat.py
```

### Run Single Message Mode
```bash
python openai_chat.py -m "your message here"
```

### Run with Different Models
```bash
python openai_chat.py --model gpt-4-turbo
python openai_chat.py --model gpt-3.5-turbo
```

### Run with Custom System Prompt
```bash
python openai_chat.py --system "You are a helpful coding assistant"
```

## API Key Configuration

The tool requires an OpenAI API key via:
- Environment variable: `OPENAI_API_KEY`
- Command-line argument: `--api-key`

The key is validated in `__init__()` at line 15-20.

## Important Implementation Details

- Conversation history is stored as a list of message dictionaries in `OpenAIChatCLI.conversation_history`
- System prompts are only added on the first message (line 29)
- The CLI supports special commands in interactive mode: `/clear`, `/history`, `/exit`, `/help`
- Default model is `gpt-4o` (line 13)
- Temperature is hardcoded to 0.7 (line 46)
