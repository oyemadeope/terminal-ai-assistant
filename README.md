# Terminal Gemini AI Assistant

A small Python terminal assistant that uses the Gemini API to answer questions in a simple interactive loop.

## Project layout

```text
terminal-ai-assistant/
├── .env                # Your local Gemini API key; never commit this file
├── .env.example        # Safe environment-variable template
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Setup

1. Make sure Python 3.10 or newer is installed.
2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Open `.env` and add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_real_gemini_key_here
   GEMINI_MODEL=gemini-2.5-flash
   ```

   The `.env` file is ignored by Git. Never share or commit your real API key.

## Run the assistant

```bash
python main.py
```

Type a question at the `You:` prompt. Type `exit` or `quit` to close the program.

## Example interaction

```text
Terminal Gemini AI Assistant
Ask a question, or type 'exit' or 'quit' to stop.

You: What is a Python list?

Assistant: A Python list is an ordered collection that can store multiple values...
Model: gemini-2.5-flash
Token usage: input=..., output=..., total=...

You: quit
Goodbye!
```

## Troubleshooting

- If the API key is missing, add it to `.env` and run the program again.
- If authentication fails, check that the Gemini key is active and copied correctly.
- If a rate-limit or quota message appears, wait and try again or check your Gemini API usage.
