def regrouper_par_jour(festival):

    return {
        journee.nom: journee.spectacles 
        for journee in festival.journees
    }

def regrouper_par_scene(festival):
    programme = {}

    for journee in festival.journees:
        for spectacle in journee.spectacles:

            if spectacle.scene not in programme:
                programme[spectacle.scene] = []

            programme[spectacle.scene].append(spectacle)

    return programme


def regrouper_par_categorie(festival):
    programme = {}

    for journee in festival.journees:
        for spectacle in journee.spectacles:

            if spectacle.categorie not in programme:
                programme[spectacle.categorie] = []

            programme[spectacle.categorie].append(spectacle)

    return programme

MODES = {
    "jour": regrouper_par_jour,
    "scene": regrouper_par_scene,
    "categorie": regrouper_par_categorie
}

def obtenir_programme(festival, mode="jour"):
    fonction_tri = MODES.get(mode, MODES["jour"])

    return fonction_tri(festival)