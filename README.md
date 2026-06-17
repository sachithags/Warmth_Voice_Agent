# Warmth Voice Agent

A voice assistant that detects when you speak in Hinglish (Hindi + English)
and automatically switches to a slower, warmer voice with respectful words
like "ji".

## What makes it different

Most voice bots sound the same no matter who they talk to. This one adapts.
If you mix Hindi and English, it becomes more polite, slows down, and
answers like a helpful local. That simple change makes conversations feel
human, not transactional.

## How it works

- **Speech‑to‑Text:** `speech_recognition` with Google Web Speech (free, no key)
- **LLM Brain:** Ollama running `llama3.2:3b` locally (no API cost, works offline)
- **Text‑to‑Speech:** Microsoft Edge TTS (`edge-tts`, free, no key)
- **Warmth Logic:** A simple word‑detection layer triggers the warm persona

## Tech Stack

Python, speech_recognition, edge-tts, requests, asyncio, Ollama

## Setup (2 minutes)

1. Clone the repository:
     git clone https://github.com/sachithags/Warmth_Voice_Agent.git
     cd Warmth_Voice_Agent

2. Install dependencies:
     pip install -r requirements.txt

3. Install and start Ollama (if you haven't already):
   
   # Download from https://ollama.com, then:
   ollama serve

5. Pull the free model (only once):
     ollama pull llama3.2:3b

6. Run the agent:
   python agent.py
   --The terminal will show "Listening..." — speak in English or Hinglish.

7. To stop, say "exit" (or press Ctrl+C).

## File structure
.
├── agent.py          # Main voice agent script
├── requirements.txt  # Python dependencies
├── .gitignore        # Ignored files (venv, .env, mp3)
├── .gitattributes    # Line‑ending handling
└── README.md

## Demo

A short demo video is coming soon. For now, try saying:

*"Kaise ho?"* → The agent will reply warmly with "ji" and a gentle tone.

## What you'll notice

- If you speak pure English, the agent answers in a normal, neutral voice.
- When you use Hinglish words ("haan", "kya", "kaise"), the agent:
  - Slows down its speech
  - Uses "ji" and speaks more respectfully
  - Keeps the conversation feeling natural

## Why this matters

India has over 100 million English speakers, but most conversations happen
in a mix of languages. Traditional voice bots fail here because they treat
all users the same. A culturally adaptive agent solves a real problem — and
this project is a small step in that direction.

## Limitations

- Uses a tiny offline model (LLaMA 3.2 3B); answers are not perfect
- Offline STT is not yet supported (Google Web Speech requires internet)
- Voice selection is limited to Edge TTS voices

## Future ideas

- Add real‑time streaming so answers start playing faster
- Containerise and deploy on HuggingFace Spaces


This README tells a clear story, shows your technical choices, and highlights the unique value—exactly what recruiters look for. Just copy it, replace the file on GitHub, and commit.
