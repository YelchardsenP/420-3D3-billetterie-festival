class Billet:

    def __init__(self, spectacle):
        self.spectacle = spectacle

    def prix(self):
        return self.spectacle.prix_base


def get_billet(type_billet, cible):

    if type_billet == "spectacle":
        return Billet(cible)

    return None