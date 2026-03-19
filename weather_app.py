from flask import Flask, render_template, request
import requests, os, json

app = Flask(__name__)

API_KEY = "499169fabbdb5bf108d3d66bb9919d7d"  # API key
DATA_FILE = "data/weather_history.json"
os.makedirs("data", exist_ok=True)

def load_history():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_history(history):
    with open(DATA_FILE, "w") as f:
        json.dump(history, f, indent=4)

@app.route("/", methods=["GET", "POST"])
def weather():
    result = None
    if request.method == "POST":
        city = request.form["city"].strip()

        # We Append country code automatically (India in our case)
        city_query = f"{city},IN"

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city_query}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if data.get("main"):
            result = {
                "city": data.get("name", city),
                "temp": data["main"]["temp"],
                "condition": data["weather"][0]["description"],
                "humidity": data["main"]["humidity"],
                "wind": data["wind"]["speed"]  # <--- Add this
            }
            history = load_history()
            history.append(result)
            save_history(history)
        else:
            # Show API error message for debugging
            result = {"error": data.get("message", "City not found")}
    return render_template("weather_index.html", result=result)

@app.route("/history")
def history():
    history = load_history()
    return render_template("weather_history.html", history=history)

if __name__ == "__main__":
    app.run(debug=True)