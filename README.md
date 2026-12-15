# Socratic1.0

A modular Python tutor powered by the Google Gemini API. Instead of handing out answers, it guides you through problems step-by-step using Socratic questioning, with one-turn overrides when you need a hint, explanation, or worked example.

## Features
- **Socratic by Default:** Guides you with focused questions rather than solving the problem for you.
- **Customizable modes:** Users can pick tutoring mode from dropdown
- **Stateless History Management:** Conversation history is managed locally and rolls back cleanly if an API call fails.
- **Plain-Text Math:** Outputs readable plain-text math in the terminal without raw LaTeX clutter.

## Project Structure
- `index.py` – Main CLI loop, command handling, and mode-switching logic.
- `prompts.py` – System instructions for each tutoring mode (`socratic`, `hint`, `direct`, `example`).
- `history.py` – Stateless chat history helpers and input validation.
- `gemini_client.py` – Gemini API wrapper and error handling.
- `testing.py` – Unit tests built with Python's `unittest` framework.
- `index.html` - The HTML file read + returned when client server requests root path.
- `style.css` - The CSS file read + returned when client side server requests it.

## Setup & Usage

1. Install the Gemini SDK:
2. Set your API key as an environment variable
3. Download FAST API
4. Run the tutor in terminal: fastapi dev index.py


## Messsage Commands (using the dropdown or pressing clear btn does the same thing)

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
-Evaluation of Socratic's preformance
-2.0 version

## Copyright
Copyright (c) 2026 Anna Gerges. All rights reserved.
