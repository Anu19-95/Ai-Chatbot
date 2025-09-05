# Open-Source AI Chatbot Web App

A full-stack, advanced AI chatbot web application in Python using only open-source models (no OpenAI, no paid APIs).

## Features

- **Interactive Web UI:** Flask-based chat interface; text & voice input/output.
- **User Authentication & Profiles:** Register, login, manage persona.
- **Personality & Context:** Multi-turn, persona-based conversations.
- **Streaming Responses:** Dynamic, real-time AI responses.
- **Robust Error Handling:** Graceful handling of API/model/network issues.
- **Service Integrations:** Weather, news, health advice (free/public APIs).
- **Conversation History & Export:** Per-user history, export chats.
- **Extensible:** Easily add new specialized bots/functions.
- **Modern, Responsive Design:** Stylish web UI with CSS and voice features.

## Setup

1. Clone this repo.
2. Install requirements:  
   `pip install -r requirements.txt`
3. Run the app:  
   `python app.py`
4. Open in your browser: [http://localhost:5000](http://localhost:5000)

## Configuration

- Set `CHATBOT_SECRET_KEY` environment variable for production.
- Weather uses [wttr.in](https://wttr.in/) (no API key needed).
- For news, you may need a free [NewsAPI](https://newsapi.org/) key (demo key included).

## Notes

- Uses Hugging Face `transformers` and `distilGPT2` for chat (easy to swap for other models).
- All logic is open-source and extensible.
- For production, swap in persistent storage and secure user management.

---

_Contributions welcome!_