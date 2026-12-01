from models.billet import Billet


class BilletFestival(Billet):

    def __init__(self, festival):
        self.festival = festival

    def prix(self):
        total = sum(
            spectacle.prix_base
            for journee in self.festival.journees
            for spectacle in journee.spectacles
        )

        return round(total * 0.75, 2)

    def reserver(self):
        # Vérifier la disponibilité de tous les spectacles
        for journee in self.festival.journees:
            for spectacle in journee.spectacles:
                if spectacle.places <= 0 or spectacle.statut == "complet":
                    return False

        # Réserver tous les spectacles
        for journee in self.festival.journees:
            for spectacle in journee.spectacles:
                spectacle.reserver()

        return True