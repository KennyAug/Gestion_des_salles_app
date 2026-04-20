class Salle:
    def __init__(self, code, description, categorie, capacite):
        self.code = code
        self.description = description
        self.categorie = categorie
        self.capacite = capacite
    def __str__(self):
        return f"Code: {self.code}, Nom: {self.description}, Categorie : {self.categorie}, Capacite: {self.capacite} "

    def afficher_infos(self):
        print(self)
