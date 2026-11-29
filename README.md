# Socratic1.0

A modular Python CLI tutor powered by the Google Gemini API. Instead of handing out answers, it guides you through problems step-by-step using Socratic questioning, with one-turn overrides when you need a hint, explanation, or worked example.

## Features
- **Socratic by Default:** Guides you with focused questions rather than solving the problem for you.
- **One-Turn Mode Overrides:** Switch to `hint`, `direct`, or `example` for a single turn. The tutor automatically snaps back to `socratic` mode afterward.
- **Stateless History Management:** Conversation history is managed locally and rolls back cleanly if an API call fails.
- **Plain-Text Math:** Outputs readable plain-text math in the terminal without raw LaTeX clutter.

## Project Structure
- `index.py` – Main CLI loop, command handling, and mode-switching logic.
- `prompts.py` – System instructions for each tutoring mode (`socratic`, `hint`, `direct`, `example`).
- `history.py` – Stateless chat history helpers and input validation.
- `gemini_client.py` – Gemini API wrapper and error handling.
- `testing.py` – Unit tests built with Python's `unittest` framework.

## Setup & Usage

1. Install the Gemini SDK:
   ```bash
   pip install google-genai
   ```

2. Set your API key as an environment variable:
   ```powershell
   $env:GEMINI_API_KEY="your_api_key_here"
   ```

3. Run the tutor:
   ```bash
   python index.py
   ```

## Commands

| Command | Action |
| :--- | :--- |
| `socratic` | Default mode—guides with questions |
| `hint` | Gives a single-step hint on your next turn |
| `direct` | Explains the relevant concepts just short of solving |
| `example` | Walks through a similar example problem |
| `clear1` | Clears the current chat history |
| `quit5` / `exit5` | Exits the application |

## Running Tests
```bash
python -m unittest -v testing.py
```
## Coming soon
-Backend and Frontend interface

-Evaluation of Socratic's preformance

## Copyright
Copyright (c) 2026 Anna Gerges. All rights reserved.
