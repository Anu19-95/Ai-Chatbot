from flask import Flask, render_template, request, session, redirect, url_for, jsonify
from chatbot import get_bot_response, load_persona
from auth import authenticate, register_user, get_profile
from services.weather import get_weather
from services.news import get_news
from services.new import get_health_advice
import os

app = Flask(__name__)
app.secret_key = os.environ.get("CHATBOT_SECRET_KEY", "your_secret_key")

# In-memory conversation history; swap for database in production
user_histories = {}

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if authenticate(username, password):
            session["user"] = username
            user_histories.setdefault(username, [])
            return redirect(url_for("chat"))
        else:
            return render_template("login.html", error="Invalid credentials.")
    return render_template("login.html")

@app.route("/register", methods=["POST"])
def register():
    username = request.form["username"]
    password = request.form["password"]
    if register_user(username, password):
        return redirect(url_for("home"))
    else:
        return render_template("login.html", error="Registration failed. User may exist.")

@app.route("/chat")
def chat():
    if "user" not in session:
        return redirect(url_for("home"))
    profile = get_profile(session["user"])
    return render_template("chat.html", user=session["user"], persona=profile.get("persona", "Friendly Assistant"))

@app.route("/api/message", methods=["POST"])
def api_message():
    if "user" not in session:
        return jsonify({"response": "Please login."})
    data = request.json
    message = data.get("message", "")
    username = session["user"]
    history = user_histories.setdefault(username, [])
    try:
        # Service integrations
        if message.lower().startswith("weather"):
            city = message.split(" ", 1)[-1]
            reply = get_weather(city)
        elif message.lower().startswith("news"):
            reply = get_news()
        elif message.lower().startswith("health"):
            symptom = message.split(" ", 1)[-1]
            reply = get_health_advice(symptom)
        else:
            persona = load_persona(get_profile(username).get("persona", "Friendly Assistant"))
            reply = get_bot_response(message, history, persona)
        history.append({"user": message, "bot": reply})
        return jsonify({"response": reply})
    except Exception as e:
        return jsonify({"response": f"Error: {str(e)}"})

@app.route("/api/history", methods=["GET"])
def api_history():
    if "user" not in session:
        return jsonify([])
    return jsonify(user_histories.get(session["user"], []))

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)