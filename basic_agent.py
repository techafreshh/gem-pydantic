import os
from dotenv import load_dotenv
from pydantic_ai import Agent

# Load environment variables from .env
load_dotenv()

# Define a basic agent with no tools using OpenRouter
# Model: openrouter/elephant-alpha
agent = Agent(
    'openrouter:openrouter/elephant-alpha',
    instructions='You are a helpful assistant. Keep your responses concise.',
)

def main():
    # Run the agent synchronously
    # Note: This will only work if OPENROUTER_API_KEY is set in .env
    print("Running agent with OpenRouter...")
    try:
        result = agent.run_sync('Explain what an AI agent is in one sentence.')
        print("\nAgent Response:")
        print(result.output)
    except Exception as e:
        print(f"\nError: {e}")
        print("\n[!] IMPORTANT: Make sure you have added your OpenRouter API key to the .env file.")
        print("The .env file should contain: OPENROUTER_API_KEY=sk-or-v1-...")

if __name__ == "__main__":
    main()
