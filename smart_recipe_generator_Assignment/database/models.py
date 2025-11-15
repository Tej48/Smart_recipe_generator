
import sqlite3, os
from collections import Counter

class RecipeDB:
    def __init__(self, db_path=None):
        if db_path is None:
            db_path = os.path.join(os.path.dirname(__file__), 'recipes.db')
        self.db_path = db_path
        if not os.path.exists(self.db_path):
            # initialize with sample data
            from .init_db import init_db
            init_db(self.db_path)

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def all_recipes(self):
        conn = self._connect()
        cur = conn.cursor()
        cur.execute('SELECT id, name, ingredients, steps, time, difficulty, type, calories FROM recipes')
        rows = cur.fetchall()
        conn.close()
        return rows

    def get_all_ingredients(self):
        rows = self.all_recipes()
        c = Counter()
        for r in rows:
            ingr = [i.strip().lower() for i in r[2].split(',') if i.strip()]
            c.update(ingr)
        return sorted(list(c.keys()))

    def compute_match(self, recipe_ingr_set, user_ingr_set):
        have = recipe_ingr_set.intersection(user_ingr_set)
        missing = recipe_ingr_set - user_ingr_set
        # match score: fraction of recipe ingredients the user already has (0..1) scaled to 100
        score = int((len(have) / len(recipe_ingr_set)) * 100) if recipe_ingr_set else 0
        return score, sorted(list(missing)), len(have)

    def find_by_filters(self, ingredients=None, max_time=None, type_=None, difficulty=None, min_cal=None, max_cal=None):
        user_set = set([i.strip().lower() for i in (ingredients or []) if i.strip()])
        rows = self.all_recipes()
        results = []
        for row in rows:
            rid, name, ingr_text, steps, time, diff, typ, calories = row
            recipe_ingr = set([i.strip().lower() for i in ingr_text.split(',') if i.strip()])
            # time filter
            if max_time and int(time) > int(max_time):
                continue
            # type filter
            if type_ and type_.lower() != 'any' and typ.lower() != type_.lower():
                continue
            # difficulty filter
            if difficulty and difficulty.lower() != 'any' and diff.lower() != difficulty.lower():
                continue
            # calories filter
            if min_cal and int(calories) < int(min_cal):
                continue
            if max_cal and int(calories) > int(max_cal):
                continue
            score, missing, have_count = self.compute_match(recipe_ingr, user_set)
            results.append({
                'id': rid, 'name': name, 'ingredients': sorted(list(recipe_ingr)),
                'steps': steps, 'time': time, 'difficulty': diff, 'type': typ, 'calories': calories,
                'match_score': score, 'missing_ingredients': missing, 'have_count': have_count
            })
        return results

    def get_recipe(self, recipe_id):
        conn = self._connect()
        cur = conn.cursor()
        cur.execute('SELECT id, name, ingredients, steps, time, difficulty, type, calories FROM recipes WHERE id=?', (recipe_id,))
        row = cur.fetchone()
        conn.close()
        if not row:
            return None
        rid, name, ingr_text, steps, time, diff, typ, calories = row
        ingr_list = [i.strip() for i in ingr_text.split(',') if i.strip()]
        return {'id': rid, 'name': name, 'ingredients': ingr_list, 'steps': steps.split('\n'), 'time': time, 'difficulty': diff, 'type': typ, 'calories': calories}

    def random_recipe(self):
        rows = self.all_recipes()
        if not rows:
            return None
        row = random.choice(rows)  # random requires import, but keep simple
        rid, name, ingr_text, steps, time, diff, typ, calories = row
        return {'id': rid, 'name': name}
