```markdown
# 🌦️ Weather Checker (Flask)

A simple web-based **Weather Checker** built with Flask. This app fetches real-time weather data using the OpenWeatherMap API and stores search history in a JSON file.

---

## 📂 Project Structure
```
weather_checker/
│
├── weather_app.py              # Main Flask application
├── data/
│   └── weather_history.json    # Stores search history
├── static/
│   └── style.css               # Styling for the app
├── templates/
│   ├── weather_index.html      # Weather input & result page
│   └── weather_history.html    # History page
```

---

## 🚀 Features
- Search weather by city (default country: India)
- Displays temperature, condition, and humidity
- Stores search history in JSON file
- View all past searches in a styled table
- Clean UI with forms and tables

---

## ⚙️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/shravyaksks/weather_checker.git
   cd weather_checker
   ```

2. **Create a virtual environment (optional)**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install flask requests
   ```

4. **Add your OpenWeatherMap API key**
   - Replace the placeholder in `weather_app.py`:
     ```python
     API_KEY = "your_api_key_here"
     ```

5. **Run the application**
   ```bash
   python weather_app.py
   ```

6. Open your browser at:
   ```
   http://127.0.0.1:5000
   ```

---

## 📸 Screenshots
- **Weather Page**: Enter a city and view weather details.
- **History Page**: View all past searches with temperature, condition, and humidity.

---

## 🛠️ Tech Stack
- **Backend**: Python (Flask)
- **Frontend**: HTML, CSS (Jinja2 templates)
- **API**: OpenWeatherMap
- **Data Storage**: JSON file

---

## 🤝 Contributing
Pull requests are welcome! For major changes, open an issue first to discuss.

---

## 📜 License
This project is licensed under the MIT License.
```

---

### 🔹 Step 4: Commit and push README
```bash
git add README.md
git commit -m "Add README.md with project details"
git push
```
