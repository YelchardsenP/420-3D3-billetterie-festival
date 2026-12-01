from flask import Flask, render_template, request, redirect, url_for
from models.models import Festival, Spectacle, Journee
from triage import obtenir_programme
from registre import Registre
from models.billet_factory import get_billet

app = Flask(__name__)

# --- Données de départ ---
# Vous remplacerez ces structures par vos propres classes au fil des stories.

FESTIVAL = {
    "nom": "Festival Montréal en Fête",
    "journees": [
        {
            "nom": "Vendredi",
            "spectacles": [
                {"nom": "Les Étoiles du Nord",  "scene": "Grande Scène",   "heure": "19h00", "categorie": "pop",      "places": 5, "prix_base": 45.0, "statut": "disponible"},
                {"nom": "DJ Soleil",             "scene": "Grande Scène",   "heure": "22h00", "categorie": "électro",  "places": 5, "prix_base": 40.0, "statut": "disponible"},
                {"nom": "Trio Harmonie",         "scene": "Scène Jazz",     "heure": "18h00", "categorie": "jazz",     "places": 3, "prix_base": 35.0, "statut": "disponible"},
            ]
        },
        {
            "nom": "Samedi",
            "spectacles": [
                {"nom": "Voix du Fleuve",        "scene": "Grande Scène",   "heure": "20h00", "categorie": "folk",     "places": 5, "prix_base": 50.0, "statut": "disponible"},
                {"nom": "Quatuor Montréal",      "scene": "Scène Classique","heure": "17h00", "categorie": "classique","places": 4, "prix_base": 55.0, "statut": "disponible"},
                {"nom": "Rythmes du Monde",      "scene": "Scène Jazz",     "heure": "21h00", "categorie": "world",    "places": 3, "prix_base": 38.0, "statut": "disponible"},
            ]
        },
        {
            "nom": "Dimanche",
            "spectacles": [
                {"nom": "Grand Finale",          "scene": "Grande Scène",   "heure": "21h00", "categorie": "pop",      "places": 5, "prix_base": 60.0, "statut": "disponible"},
                {"nom": "Jazz Fusion Session",   "scene": "Scène Jazz",     "heure": "16h00", "categorie": "jazz",     "places": 3, "prix_base": 35.0, "statut": "disponible"},
                {"nom": "Acoustic Corner",       "scene": "Scène Émergence","heure": "14h00", "categorie": "folk",     "places": 2, "prix_base": 25.0, "statut": "disponible"},
            ]
        },
    ]
}

# Conversion du dicto en objets Python

journees_objets = []

for journee_data in FESTIVAL["journees"]:

    spectacles_objets = []

    for spectacle_data in journee_data["spectacles"]:

        spectacle = Spectacle(
            nom=spectacle_data["nom"],
            scene=spectacle_data["scene"],
            heure=spectacle_data["heure"],
            categorie=spectacle_data["categorie"],
            places=spectacle_data["places"],
            prix_base=spectacle_data["prix_base"],
            statut=spectacle_data.get("statut", "disponible")
        )
        
        spectacles_objets.append(spectacle)

    journee = Journee(
        nom=journee_data["nom"],
        spectacles=spectacles_objets
    )

    journees_objets.append(journee)

festival_objet = Festival(
    nom=FESTIVAL["nom"],
    journees=journees_objets
)

## --- Routes Flask ---

@app.route("/")
def accueil():
    tri = request.args.get("tri", "jour")


    # Construction du programme selon tri (story 2)

    programme = obtenir_programme(festival_objet, tri)
    

    return render_template("accueil.html", festival=festival_objet, programme=programme, tri=tri)


@app.route("/reserver", methods=["GET"])
def reserver():
    # Récupérer tous les spectacles disponibles (toutes journées confondues)
    disponibles = [
        s for j in festival_objet.journees
        for s in j.spectacles
        if s.statut != "complet"
    ]
    return render_template("reservation.html", spectacles=disponibles)


@app.route("/reserver", methods=["POST"])
def reserver_post():
    nom_client    = request.form["nom_client"]
    nom_spectacle = request.form["spectacle"]

    spectacle_choisi = None
    for journee in festival_objet.journees:
        for s in journee.spectacles:
            if s.nom == nom_spectacle:
                spectacle_choisi = s
                break

    if spectacle_choisi is None or spectacle_choisi.statut == "complet":
        disponibles = [s for j in festival_objet.journees for s in j.spectacles if s.statut != "complet"]
        return render_template("reservation.html",
                               spectacles=disponibles,
                               erreur="Ce spectacle est complet ou introuvable.")

    # Créer le billet et enregistrer la réservation — à vous d'implémenter
    billet = get_billet("spectacle", spectacle_choisi)   # votre fabrique
    succes = Registre().ajouter(nom_client, billet)               # votre registre



    if not succes:
        disponibles = [
            s for j in festival_objet.journees
            for s in j.spectacles
            if s.statut != "complet" and s.places > 0
        ]

        return render_template(
            "reservation.html",
            spectacles=disponibles,
            erreur="Ce spectacle est complet ou introuvable."
        )
    
    return redirect(url_for("confirmation",
                            nom=nom_client,
                            type_billet="spectacle",
                            cible=spectacle_choisi.nom,
                            prix=billet.prix()))


@app.route("/confirmation")
def confirmation():
    return render_template("confirmation.html",
                           nom=request.args.get("nom"),
                           type_billet=request.args.get("type_billet"),
                           cible=request.args.get("cible"),
                           prix=request.args.get("prix"))


if __name__ == "__main__":
    app.run(debug=True)