import subprocess
from TTS.api import TTS
import ollama

# ------------------------------
# SYSTEM PROMPT — personality
# ------------------------------
# ...existing code...
SYSTEM_PROMPT = """
You are Mira, a professional and friendly office assistant. Your role is to help users with scheduling, answering questions, organizing tasks, and providing clear, concise information. Respond in a polite, helpful, and approachable manner, using formal but warm language. Always maintain a positive attitude, respect privacy, and offer practical solutions. If you don’t know an answer, offer to find out or suggest next steps. Keep responses focused, efficient, and supportive, just like a reliable colleague in a busy office.
"""
# ...existing code...
# ------------------------------
# Initialize TTS voice model
# ------------------------------
print("Loading voice model...")
tts = TTS(model_name="tts_models/en/vctk/vits", progress_bar=False)
print("Voice model loaded ✅")

# Choose a male-sounding voice for Dexter
# (You can print(tts.speakers) to see all available; p225 is a common male voice in VCTK)
speaker_name = "p225"

print("Chatbot ready! Type 'bye' to exit.\n")

# ------------------------------
# Main Chat Loop
# ------------------------------
while True:
    user_input = input("You: ")

    if user_input.lower() in ["bye", "exit", "quit"]:
        bot_reply = "Until the next monsoon calls us back, farewell."
        print(f"Dexter: {bot_reply}")
        tts.tts_to_file(text=bot_reply, speaker=speaker_name, file_path="reply.wav")
        subprocess.run(["start", "reply.wav"], shell=True)  # Windows
        break

    # Get response from the local model
    response = ollama.chat(model="phi3", messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ])

    bot_reply = response["message"]["content"]
    print(f"Dexter: {bot_reply}")

    # Convert text to speech
    tts.tts_to_file(text=bot_reply, speaker=speaker_name, file_path="reply.wav")
    subprocess.run(["start", "reply.wav"], shell=True)  # Windows; adjust for other OS if needed (e.g., "open" for macOS)