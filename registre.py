class Registre:

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Registre, cls).__new__(cls)
            cls._instance._initialiser([])
        
        return cls._instance

    def _initialiser(self, liste_reservations):
        self.liste_reservations = liste_reservations

    def ajouter(self, nom_client, billet):

        spectacle = billet.spectacle

        if not spectacle.reserver():
            return False

        nouvelle_reservation = {
            "nom_client": nom_client,
            "billet": billet
        }

        self.liste_reservations.append(nouvelle_reservation)

        return True

    def lister(self):
        return self.liste_reservations

    def total(self):
        return len(self.liste_reservations)



       


#TESTS TERMINAL

#>>> from registre import Registre
#>>> r1 = Registre()
#... r2 = Registre()
#... 
#>>> print(r1 is r2)
#True
#>>> r1.ajouter("Marie", "Les Étoiles du Nord")
#>>> print(r2.total())
#1
#>>> 