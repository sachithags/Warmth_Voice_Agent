import speech_recognition as sr
import edge_tts
import asyncio
import os
import sys
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def call_ollama(prompt):
    payload = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }
    r = requests.post(OLLAMA_URL, json=payload)
    return r.json()["response"].strip()

# WARMTH MODE LOGIC
def detect_warmth(user_text):
    warm_words = ["नमस्ते", "haan", "ji", "kya", "hai", "main", "mujhe", "kaise", "karo", "batao"]
    return any(word in user_text.lower() for word in warm_words)

def build_prompt(user_text, warm_mode):
    if warm_mode:
        system_prompt = (
            "You are a warm, respectful Indian assistant. Always use 'ji' and speak gently. "
            "Keep answers short (2 sentences)."
        )
    else:
        system_prompt = "You are a helpful assistant. Keep answers short."
    return f"{system_prompt}\nUser: {user_text}\nAssistant:"

def respond_with_warmth(user_text):
    warm = detect_warmth(user_text)
    prompt = build_prompt(user_text, warm)
    clean_text = call_ollama(prompt)          # <-- now inside the function

    if warm and not clean_text.startswith("ji"):
        clean_text = "ji, " + clean_text
    tts_rate = "-20%" if warm else "+0%"
    tts_voice = "en-IN-NeerjaNeural"
    return clean_text, tts_voice, tts_rate

# SPEECH-TO-TEXT
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... (speak now)")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        print(f"You: {text}")
        return text
    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""
    except sr.RequestError:
        print("Speech recognition service error")
        return ""

# TEXT-TO-SPEECH
async def speak(text, voice, rate):
    communicate = edge_tts.Communicate(text, voice=voice, rate=rate)
    await communicate.save("response.mp3")
    if sys.platform == "win32":
        os.system("start response.mp3")
    elif sys.platform == "darwin":
        os.system("afplay response.mp3")
    else:
        os.system("xdg-open response.mp3")

# MAIN LOOP
async def main():
    print("Warmth Voice Agent started. Say 'exit' to quit.")
    while True:
        user_input = listen()
        if not user_input:
            continue
        if "exit" in user_input.lower():
            print("Goodbye!")
            break
        reply, voice, rate = respond_with_warmth(user_input)
        print(f"Bot: {reply}")
        await speak(reply, voice, rate)

if __name__ == "__main__":
    asyncio.run(main())