class Billet:

    def __init__(self, spectacle=None):
        self.spectacle = spectacle

    def prix(self):
        raise NotImplementedError

    def reserver(self):
        raise NotImplementedError