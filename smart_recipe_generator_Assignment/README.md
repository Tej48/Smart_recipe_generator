
# Smart Recipe Generator (Professional)

## Overview
A polished Flask web app that suggests recipes based on available ingredients, ranks matches by score (how many ingredients you already have),
shows missing ingredients, supports filters (type, time, difficulty, calories), and includes a "Surprise Me" feature.

## Tech Stack
- Python 3.x, Flask
- SQLite3 (recipes.db)
- Tailwind CSS via CDN for modern UI
- Vanilla JavaScript for interactivity (autocomplete, Surprise Me)

## How to run
1. Create & activate virtualenv (recommended)
   ```bash
   python3 -m venv venv
   source venv/bin/activate        # macOS/Linux
   venv\Scripts\activate         # Windows PowerShell
   ```
2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
3. Initialize database (optional — DB included):
   ```bash
   python database/init_db.py
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser.

## Project highlights for interview
- Clean MVC-like structure
- OOP-focused database access (`database/models.py`)
- Matching algorithm uses set operations and computes a match score and missing ingredients
- Demonstrates data structures, algorithms, DB usage, web development, and UX considerations
- Easily extendable (favorites, authentication, external nutrition APIs)

## Future Improvements (talking points)
- Add user accounts & favorites
- Use external nutrition APIs for accurate calorie data
- Add a REST API for mobile clients
- Integrate fuzzy matching / synonym mapping for ingredients
