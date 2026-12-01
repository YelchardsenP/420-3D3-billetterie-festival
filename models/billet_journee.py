from models.billet import Billet


class BilletJournee(Billet):

    def __init__(self, journee):
        self.journee = journee

    def prix(self):
        total = sum(
            spectacle.prix_base
            for spectacle in self.journee.spectacles
        )

        return round(total * 0.85, 2)

    def reserver(self):
        # Vérifier que tous les spectacles ont des places
        for spectacle in self.journee.spectacles:
            if spectacle.places <= 0 or spectacle.statut == "complet":
                return False

        # Réserver tous les spectacles
        for spectacle in self.journee.spectacles:
            spectacle.reserver()

        return True