
from flask import Flask, render_template, request, redirect, url_for, jsonify
from database.models import RecipeDB
import os, random

app = Flask(__name__)
db = RecipeDB(os.path.join(os.path.dirname(__file__), 'database', 'recipes.db'))

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        ingredients = request.form.get('ingredients','')
        type_ = request.form.get('type','Any')
        max_time = request.form.get('max_time','')
        difficulty = request.form.get('difficulty','Any')
        min_cal = request.form.get('min_cal','')
        max_cal = request.form.get('max_cal','')
        ingredients_list = [i.strip() for i in ingredients.split(',') if i.strip()]
        return redirect(url_for('results', ing=','.join(ingredients_list), t=type_, mt=max_time, d=difficulty, minc=min_cal, maxc=max_cal))
    # fetch list of known ingredients for autocomplete
    known = db.get_all_ingredients()
    return render_template('index.html', known_ingredients=known)

@app.route('/results')
def results():
    ing = request.args.get('ing','')
    t = request.args.get('t','Any')
    mt = request.args.get('mt','')
    d = request.args.get('d','Any')
    minc = request.args.get('minc','')
    maxc = request.args.get('maxc','')
    ing_list = [i.strip() for i in ing.split(',') if i.strip()]
    matches = db.find_by_filters(ingredients=ing_list, max_time=mt or None, type_=t, difficulty=d, min_cal=minc or None, max_cal=maxc or None)
    # compute match score and missing count (already in DB function), sort by score desc then time asc
    matches = sorted(matches, key=lambda r: (-r['match_score'], int(r['time'])))
    return render_template('results.html', matches=matches, search={'ingredients':ing, 'type':t, 'max_time':mt, 'difficulty':d, 'min_cal':minc, 'max_cal':maxc})

@app.route('/recipe/<int:rid>')
def recipe(rid):
    r = db.get_recipe(rid)
    if not r:
        return "Recipe not found", 404
    return render_template('recipe.html', recipe=r)

@app.route('/surprise')
def surprise():
    r = db.random_recipe()
    return redirect(url_for('recipe', rid=r['id']))

# API endpoint for autocomplete suggestions
@app.route('/api/suggest')
def suggest():
    q = request.args.get('q','').lower()
    known = db.get_all_ingredients()
    suggestions = [k for k in known if q in k.lower()]
    return jsonify(suggestions[:10])

if __name__ == '__main__':
    app.run(debug=True)
