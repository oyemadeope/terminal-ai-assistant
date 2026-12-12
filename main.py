"""A simple terminal AI assistant powered by the Gemini API."""

import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


SYSTEM_PROMPT = (
    "You are a friendly learning assistant. Explain concepts simply and clearly, "
    "using short examples when helpful. If you are unsure about a fact, say so "
    "instead of inventing an answer."
)
DEFAULT_MODEL = "gemini-2.5-flash"


def create_client() -> genai.Client:
    """Load environment variables and create an authenticated Gemini client."""
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing. Add your Gemini API key to the .env file "
            "and try again."
        )

    return genai.Client(api_key=api_key)


def ask_assistant(client: genai.Client, question: str, model: str):
    """Send one question to Gemini and return the response."""
    return client.models.generate_content(
        model=model,
        contents=question,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )


def print_response(response, model: str) -> None:
    """Print the answer and any available response metadata."""
    print(f"\nAssistant: {response.text}")
    print(f"Model: {model}")

    usage = getattr(response, "usage_metadata", None)
    if usage:
        input_tokens = getattr(usage, "prompt_token_count", "unavailable")
        output_tokens = getattr(usage, "candidates_token_count", "unavailable")
        total_tokens = getattr(usage, "total_token_count", "unavailable")
        print(
            "Token usage: "
            f"input={input_tokens}, output={output_tokens}, total={total_tokens}"
        )
    else:
        print("Token usage: unavailable")


def main() -> None:
    """Run the interactive terminal assistant."""
    try:
        client = create_client()
    except ValueError as error:
        print(f"Configuration error: {error}")
        return

    load_dotenv()
    model = os.getenv("GEMINI_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL

    print("Terminal Gemini AI Assistant")
    print("Ask a question, or type 'exit' or 'quit' to stop.")

    while True:
        try:
            question = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not question:
            print("Please enter a question.")
            continue

        try:
            response = ask_assistant(client, question, model)
            print_response(response, model)
        except Exception as error:
            error_text = str(error).lower()
            if "401" in error_text or "403" in error_text or "authentication" in error_text:
                print("Authentication error: check that your Gemini API key is valid.")
            elif "429" in error_text or "rate limit" in error_text or "quota" in error_text:
                print("Rate limit or quota reached: wait a moment and try again.")
            else:
                print(f"Gemini API error: {error}")


if __name__ == "__main__":
    main()
