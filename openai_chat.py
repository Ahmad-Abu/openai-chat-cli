#!/usr/bin/env python3
"""
OpenAI Chat CLI - Interactive chat with OpenAI models
"""

import os
import sys
import argparse
from openai import OpenAI
from typing import List, Dict

class OpenAIChatCLI:
    def __init__(self, api_key: str = None, model: str = "gpt-4o"):
        """Initialize the OpenAI chat client."""
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError(
                "OpenAI API key not found. Set OPENAI_API_KEY environment variable "
                "or pass it via --api-key argument"
            )

        self.client = OpenAI(api_key=self.api_key)
        self.model = model
        self.conversation_history: List[Dict[str, str]] = []

    def chat(self, message: str, system_prompt: str = None) -> str:
        """Send a message and get a response."""
        # Add system prompt if provided and this is the first message
        if system_prompt and not self.conversation_history:
            self.conversation_history.append({
                "role": "system",
                "content": system_prompt
            })

        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": message
        })

        try:
            # Make API call
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                temperature=0.7,
            )

            # Extract assistant's reply
            assistant_message = response.choices[0].message.content

            # Add to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })

            return assistant_message

        except Exception as e:
            return f"Error: {str(e)}"

    def clear_history(self):
        """Clear the conversation history."""
        self.conversation_history = []
        print("Conversation history cleared.")

    def show_history(self):
        """Display the conversation history."""
        if not self.conversation_history:
            print("No conversation history.")
            return

        print("\n--- Conversation History ---")
        for msg in self.conversation_history:
            role = msg["role"].upper()
            content = msg["content"]
            print(f"\n{role}:\n{content}")
        print("\n--- End of History ---\n")

def interactive_mode(chat_client: OpenAIChatCLI, system_prompt: str = None):
    """Run the CLI in interactive mode."""
    print(f"\n🤖 OpenAI Chat CLI (Model: {chat_client.model})")
    print("Commands:")
    print("  /clear    - Clear conversation history")
    print("  /history  - Show conversation history")
    print("  /exit     - Exit the chat")
    print("  /help     - Show this help message")
    print("\nStart chatting!\n")

    first_message = True

    while True:
        try:
            # Get user input
            user_input = input("You: ").strip()

            if not user_input:
                continue

            # Handle commands
            if user_input.startswith("/"):
                if user_input == "/exit":
                    print("Goodbye!")
                    break
                elif user_input == "/clear":
                    chat_client.clear_history()
                    first_message = True
                    continue
                elif user_input == "/history":
                    chat_client.show_history()
                    continue
                elif user_input == "/help":
                    print("\nCommands:")
                    print("  /clear    - Clear conversation history")
                    print("  /history  - Show conversation history")
                    print("  /exit     - Exit the chat")
                    print("  /help     - Show this help message\n")
                    continue
                else:
                    print(f"Unknown command: {user_input}")
                    continue

            # Send message and get response
            if first_message:
                response = chat_client.chat(user_input, system_prompt=system_prompt)
                first_message = False
            else:
                response = chat_client.chat(user_input)

            print(f"\nAssistant: {response}\n")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break

def single_message_mode(chat_client: OpenAIChatCLI, message: str, system_prompt: str = None):
    """Send a single message and exit."""
    response = chat_client.chat(message, system_prompt=system_prompt)
    print(response)

def main():
    parser = argparse.ArgumentParser(
        description="OpenAI Chat CLI - Interactive chat with OpenAI models"
    )
    parser.add_argument(
        "--api-key",
        help="OpenAI API key (or set OPENAI_API_KEY environment variable)"
    )
    parser.add_argument(
        "--model",
        default="gpt-4o",
        help="Model to use (default: gpt-4o). Options: gpt-4o, gpt-4-turbo, gpt-4, gpt-3.5-turbo"
    )
    parser.add_argument(
        "--system",
        help="System prompt to set the assistant's behavior"
    )
    parser.add_argument(
        "--message", "-m",
        help="Send a single message and exit (non-interactive mode)"
    )

    args = parser.parse_args()

    try:
        # Initialize chat client
        chat_client = OpenAIChatCLI(api_key=args.api_key, model=args.model)

        # Run in appropriate mode
        if args.message:
            single_message_mode(chat_client, args.message, system_prompt=args.system)
        else:
            interactive_mode(chat_client, system_prompt=args.system)

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
