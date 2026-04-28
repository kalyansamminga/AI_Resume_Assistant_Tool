# Resume Assistant

An AI-powered web app that generates a tailored resume and cover letter from a job description and your background — streamed live using Claude Opus 4.7.

## How it works

Paste a job posting and your experience into the two input fields, then click **Generate**. The app calls Claude via the Anthropic API with adaptive thinking enabled and streams the response back in real time. Output is split into a **Resume** tab and a **Cover Letter** tab, both rendered as formatted markdown. You can copy or download either document when generation is complete.

## Stack

- **Backend:** Python / Flask — one route serves the UI, one streams SSE from the Anthropic API
- **Frontend:** Vanilla JS + HTML/CSS — no framework, uses the `marked` library to render markdown
- **AI:** Claude Opus 4.7 with `thinking: { type: "adaptive" }` and ephemeral prompt caching on the system prompt

## Setup

**Prerequisites:** Python 3.9+, an [Anthropic API key](https://console.anthropic.com/)

```bash
git clone <repo-url>
cd resume_assistant

python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

pip install -r requirements.txt

export ANTHROPIC_API_KEY=your_key_here   # Windows: set ANTHROPIC_API_KEY=your_key_here

python app.py
```

Open [http://localhost:5001](http://localhost:5001) in your browser.

## Project structure

```
resume_assistant/
├── app.py               # Flask app and streaming /generate endpoint
├── requirements.txt     # flask, anthropic
└── templates/
    └── index.html       # Single-page UI with all styles and JS inline
```

## Usage tips

- The more detail you include in the **Your Background** field, the better the output. List specific accomplishments with numbers wherever possible.
- Generation takes roughly 20–40 seconds due to the thinking step.
- The **Copy** button copies the raw markdown; **Download .txt** saves it as a plain text file.
