from models.billet_spectacle import BilletSpectacle
from models.billet_journee import BilletJournee
from models.billet_festival import BilletFestival

def get_billet(type_billet, cible):

    if type_billet == "spectacle":
        return BilletSpectacle(cible)

    elif type_billet == "journee":
        return BilletJournee(cible)

    elif type_billet == "festival":
        return BilletFestival(cible)

    return None