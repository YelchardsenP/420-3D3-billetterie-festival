from models.billet import Billet

class BilletSpectacle(Billet):

    def __init__(self, spectacle):
        super().__init__(spectacle)

    def prix(self):
        return self.spectacle.prix_base


