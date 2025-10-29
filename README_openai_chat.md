# OpenAI Chat CLI

A Python command-line interface for chatting with OpenAI models (GPT-4, GPT-4o, GPT-4 Turbo, etc.).

## Features

- Interactive chat mode with conversation history
- Single message mode for quick queries
- Support for all OpenAI chat models
- Custom system prompts
- Conversation history management
- Simple and intuitive commands

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install directly:

```bash
pip install openai
```

### 2. Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key (it starts with `sk-`)

### 3. Set Your API Key

**Option A: Environment Variable (Recommended)**

```bash
export OPENAI_API_KEY='sk-your-api-key-here'
```

To make it permanent, add it to your `~/.zshrc` or `~/.bash_profile`:

```bash
echo 'export OPENAI_API_KEY="sk-your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

**Option B: Pass as Argument**

```bash
python openai_chat.py --api-key sk-your-api-key-here
```

### 4. Make the Script Executable (Optional)

```bash
chmod +x openai_chat.py
```

## Usage

### Interactive Mode

Start an interactive chat session:

```bash
python openai_chat.py
```

With a specific model:

```bash
python openai_chat.py --model gpt-4-turbo
```

With a custom system prompt:

```bash
python openai_chat.py --system "You are a helpful coding assistant specializing in Python."
```

### Interactive Commands

While in interactive mode, you can use these commands:

- `/clear` - Clear conversation history and start fresh
- `/history` - Show the full conversation history
- `/exit` - Exit the chat
- `/help` - Show help message

### Single Message Mode

Send a single message and exit:

```bash
python openai_chat.py -m "Explain quantum computing in simple terms"
```

With a system prompt:

```bash
python openai_chat.py --system "You are a poet" -m "Write a haiku about programming"
```

## Available Models

- `gpt-4o` (default) - Latest GPT-4 optimized model
- `gpt-4-turbo` - GPT-4 Turbo
- `gpt-4` - Original GPT-4
- `gpt-3.5-turbo` - Faster and cheaper option

Example:

```bash
python openai_chat.py --model gpt-3.5-turbo
```

## Examples

### Basic Chat

```bash
$ python openai_chat.py

🤖 OpenAI Chat CLI (Model: gpt-4o)
Commands:
  /clear    - Clear conversation history
  /history  - Show conversation history
  /exit     - Exit the chat
  /help     - Show this help message

Start chatting!

You: What is Python?