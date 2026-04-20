from data.dao_salle import DataSalle


class ServiceSalle:

    def __init__(self):
        self.dao_salle = DataSalle()
    def ajouter_salle(self, salle):
        if salle.code and salle.description and salle.categorie and salle.capacite:
            if salle.capacite >= 1:
                self.dao_salle.insert_salle(salle)
                return True, "Salle ajoutée"
            else:
                return False, "Erreur : Capacité inférieur à 1"
        else:
            return False, "Tous les champs doit être remplis"

    def modifier_salle(self, salle):
        if salle.code and salle.description and salle.categorie and salle.capacite:
            if salle.capacite >= 1:
                self.dao_salle.update_salle(salle)
                return True
            else:
                return False, "Erreur : Capacité inférieur à 1"
        else:
            return False, "Tous les champs doit être remplis"

    def supprimer_salle(self, code):
        if code:
            self.dao_salle.delete_salle(code)
            return True
        else:
            return False, "Code non valide"

    def rechercher_salle(self, code):
        if code:
            self.dao_salle.get_salle(code)
            return True
        else:
            return False, "Code non valide"

    def recuperer_salles(self):
        salles = self.dao_salle.get_salles()

        if salles:
            return salles
        else:
            return False, "Aucune salle"
