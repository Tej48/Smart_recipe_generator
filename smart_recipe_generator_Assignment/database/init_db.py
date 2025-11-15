
import sqlite3, os, textwrap

sample_recipes = [
    {
        'name': 'Tomato Rice',
        'ingredients': ['rice','tomato','onion','salt','oil','cumin'],
        'steps': '1. Cook rice.\n2. Saute onion and tomato with spices.\n3. Mix with rice and serve.',
        'time': 25, 'difficulty': 'Easy', 'type': 'Veg', 'calories': 350
    },
    {
        'name': 'Veg Pulao',
        'ingredients': ['rice','carrot','peas','onion','spices','oil'],
        'steps': '1. Saute veg and spices.\n2. Add rice and water, cook until done.',
        'time': 30, 'difficulty': 'Medium', 'type': 'Veg', 'calories': 420
    },
    {
        'name': 'Egg Fried Rice',
        'ingredients': ['rice','egg','onion','soy sauce','oil','salt'],
        'steps': '1. Scramble eggs and set aside.\n2. Fry onion, add rice and soy sauce, mix egg in.',
        'time': 20, 'difficulty': 'Easy', 'type': 'Non-Veg', 'calories': 450
    },
    {
        'name': 'Chana Masala',
        'ingredients': ['chickpeas','tomato','onion','garlic','spices','oil'],
        'steps': '1. Saute onion and spices.\n2. Add tomato and chickpeas, simmer.',
        'time': 35, 'difficulty': 'Medium', 'type': 'Vegan', 'calories': 300
    },
    {
        'name': 'Paneer Butter Masala',
        'ingredients': ['paneer','tomato','cream','butter','onion','spices'],
        'steps': '1. Make gravy.\n2. Add paneer and simmer.',
        'time': 40, 'difficulty': 'Medium', 'type': 'Veg', 'calories': 550
    },
    {
        'name': 'Masoor Dal',
        'ingredients': ['masoor dal','tomato','turmeric','salt','oil','cumin'],
        'steps': '1. Cook dal.\n2. Temper with spices and serve.',
        'time': 30, 'difficulty': 'Easy', 'type': 'Veg', 'calories': 320
    },
    {
        'name': 'Chicken Curry',
        'ingredients': ['chicken','onion','tomato','garlic','spices','oil'],
        'steps': '1. Saute spices and onion.\n2. Add chicken and cook.',
        'time': 50, 'difficulty': 'Medium', 'type': 'Non-Veg', 'calories': 600
    },
    {
        'name': 'Aloo Gobi',
        'ingredients': ['potato','cauliflower','tomato','turmeric','salt','oil'],
        'steps': '1. Cook potatoes and cauliflower with spices.',
        'time': 35, 'difficulty': 'Easy', 'type': 'Veg', 'calories': 280
    }
]

def init_db(path=None):
    if path is None:
        path = os.path.join(os.path.dirname(__file__), 'recipes.db')
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    cur.execute('''CREATE TABLE IF NOT EXISTS recipes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        ingredients TEXT,
        steps TEXT,
        time INTEGER,
        difficulty TEXT,
        type TEXT,
        calories INTEGER
    )''')
    conn.commit()
    cur.execute('DELETE FROM recipes')
    for r in sample_recipes:
        cur.execute("INSERT INTO recipes (name, ingredients, steps, time, difficulty, type, calories) VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (r['name'], ','.join(r['ingredients']), r['steps'], r['time'], r['difficulty'], r['type'], r['calories']))
    conn.commit()
    conn.close()
    print(f"Initialized DB at {path} with {len(sample_recipes)} recipes.")
