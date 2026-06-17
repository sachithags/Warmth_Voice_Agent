# Warmth Voice Agent

A voice assistant that detects code‑mixing (Hindi + English) and automatically
switches to a slower, warmer tone with respectful address like "ji".

## What Makes It Different

Most voice bots sound robotic and impersonal. This agent adapts its speaking
style to the user's language — if you speak in Hinglish, it becomes warmer,
slower, and uses culturally appropriate words.

## How It Works

- **Speech‑to‑Text:** Google Web Speech API (free, no key)
- **LLM Reasoning:** Gemini 1.5 Flash (free tier)
- **Text‑to‑Speech:** Microsoft Edge TTS (free, no key)
- **Logic:** Simple word detection triggers Warmth Mode

## Setup

1. Clone the repo
2. Create a `.env` file with `GEMINI_API_KEY=your_key`
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python agent.py`
5. Speak — the agent will respond aloud.

## Limitations

- Gemini free tier has rate limits (60 req/min); more than enough for a demo.
- Offline STT not supported yet.
- Voice selection limited to Edge TTS voices.