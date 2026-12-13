
#Flask et render_template (vu dans le slide 13
# du cours : éditeur de code montrant 'from flask import Flask, render_template')
# Flask est le framework de développement web côté serveur (slide 5 du cours)
from flask import Flask, render_template, request, jsonify

# Création de l'application Flask (slide 13 : app = Flask(__name__))
app = Flask(__name__)


persons = [
    {"nom": "nom-1", "prenom": "prenom-1", "points": 5},
    {"nom": "nom-2", "prenom": "prenom-2", "points": 10},
    {"nom": "nom-3", "prenom": "prenom-3", "points": 15},
]

# Compteur d'identifiants (équivalent à la variable 'lignes' en JS)
next_id = 4



# Le décorateur @app.route permet de définir une route (slide 13)
@app.route("/")
def index():
    # On calcule le nombre de lignes et le total des points
    # Ici on utilise une boucle for (vue dans le slide 45)
    total_points = 0
    for p in persons:
        total_points += p["points"]

    # render_template sert à injecter des données dans un template Jinja2
    # (slide 13 : return render_template('home.html'))
    return render_template(
        "index.html",
        persons=persons,
        row_count=len(persons),
        total_points=total_points,
    )


@app.route("/addPerson", methods=["GET", "POST"])
def addPerson():
    global next_id

    if request.method == "POST":
        # Récupération des données du formulaire (slide 5 : HTTP/Formulaires)
        # request.form permet de lire les champs POST
        nom = request.form.get("input_nom", "").strip()
        prenom = request.form.get("input_prenom", "").strip()
        points_str = request.form.get("input_points", "").strip()

        # Validation basique (comme le alert() du TP4_2)
        if nom and prenom and points_str.isdigit():
            persons.append({
                "id": next_id,
                "nom": nom,
                "prenom": prenom,
                "points": int(points_str),
            })
            next_id += 1
            # Après l'ajout, on redirige vers l'accueil
            return index()

    # GET : affichage du formulaire d'ajout
    return render_template("formAdd.html")


@app.route("/deletePerson", methods=["GET", "POST"])
def deletePerson():
    if request.method == "POST":
        # Récupération des IDs cochés dans le formulaire
        # getlist permet de récupérer plusieurs valeurs pour un même nom
        ids_to_delete = request.form.getlist("selected_ids")

        # On parcourt la liste par compréhension (boucle for, slide 45)
        # et on garde uniquement les personnes dont l'id n'est pas coché
        persons[:] = [p for p in persons if str(p["id"]) not in ids_to_delete]

        return index()

    # GET : affichage du formulaire de suppression
    return render_template("formDelete.html", persons=persons)


@app.route("/dataJson")
def dataJson():
    # jsonify transforme le dictionnaire Python en JSON
    # (équivalent du console.log(persons) en JS, mais accessible via HTTP)
    return render_template("dataJson.html", persons=persons)


if __name__ == "__main__":
    app.run(debug=True)