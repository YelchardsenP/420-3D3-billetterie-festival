from flask import Flask, render_template, request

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

# CLASSES PYTHON
class Spectacle:
    
    def __init__(self, nom, scene, heure, categorie, places, prix_base, statut = "disponible"):
        self.nom = nom
        self.scene = scene
        self.heure = heure
        self.categorie = categorie
        self.places = places
        self.prix_base = prix_base
        self.statut = statut

    def __repr__(self):
        return f"Spectacle('{self.nom}', {self.heure})"

    def __eq__(self, autre):
        if not isinstance(autre, Spectacle):
            return False

        return self.nom == autre.nom and self.heure == autre.heure

    def reserver(self):

        if self.statut == "complet" or self.places <= 0:
           return False

        self.places -= 1

        if self.places == 0:
            self.statut = "complet"

        return True

        
class Journee:
    
    def __init__(self, nom, spectacles):
        self.nom = nom
        self.spectacles = spectacles

class Festival:
    
    def __init__(self, nom, journees):
        self.nom = nom
        self.journees = journees


#TEST TERMINAL

#>>> from models import Spectacle
#>>> s1 = Spectacle("Les Étoiles du Nord", "Grande Scène", "19h00\
#", "pop", 5, 45.0)
#... 
#... s2 = Spectacle("Les Étoiles du Nord", "Grande Scène", "19h00\
#", "pop", 5, 45.0)
#... s1 == s2
#... 
#True
#>>>