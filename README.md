# Mira — Office Assistant Bot

Lightweight local chatbot that uses Ollama for LLM responses and Coqui TTS for spoken replies.

## Features
- Local LLM chat (model: `phi3`)
- Text-to-speech via `TTS.api` (model: `tts_models/en/vctk/vits`)
- Simple Windows playback of generated `reply.wav`
- Polite, office-assistant personality (SYSTEM_PROMPT in `mira_chatbot.py`)

## Prerequisites
- Windows
- Python 3.13 installed (this project expects 3.13)
- Ollama installed and the `phi3` model available
- Internet only for initial model pulls; runtime is local

## Quick setup (recommended)
Open PowerShell in the project folder `E:\PROJECT D\bot` and run:

```powershell
# create venv with Python 3.13
py -3.13 -m venv botenv

# activate venv
botenv\Scripts\activate

# upgrade pip and install dependencies (if you have requirements.txt)
python -m pip install --upgrade pip
pip install -r requirements.txt
# OR, install minimal packages if no requirements file:
pip install TTS ollama
