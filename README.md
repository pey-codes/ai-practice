# AI Practice

Three small Python command-line tools that use Google's Gemini API. I built them in Week 12 of my 16-week roadmap to learn how to connect a Python script to an AI model.

## Tools

- **`summarize.py`**: paste in a piece of text and get a short summary.
- **`rewriter.py`**: paste in text, choose a style (formal, friendly, short...) and get it rewritten.
- **`translator.py`**: paste in text, choose a language and get the translation. It checks for empty input before calling the AI.

## How to run

1. Clone the repo and create a virtual environment:
   ```
   py -m venv .venv
   .venv\Scripts\activate
   ```
2. Install the packages:
   ```
   pip install -r requirements.txt
   ```
3. Get a free API key from Google AI Studio and create a `.env` file in the project folder:
   ```
   GEMINI_API_KEY=your-key-here
   ```
4. Run any tool, for example:
   ```
   py summarize.py
   ```

## What I learned

- A prompt is just a string, so changing the wording, audience or format of the instruction changes the AI's answer.
- API keys belong in a `.env` file that is listed in `.gitignore`, never in the code or on GitHub.
- Users type unexpected things, so I tested my own scripts with empty input, gibberish, a fake language, a prompt-injection attempt and a very long text. Empty input was the one weak spot, so I added a check before the AI call.
- Building a prompt from variables means paying attention to spaces, colons and `+` signs.

## Tech

Python, `google-genai`, `python-dotenv`