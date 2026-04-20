from services.service_salle import ServiceSalle
from models.salle import Salle



service = ServiceSalle()

#rechercher une salle
resultat = service.rechercher_salle("C-667")
print(resultat)
#supp une salle
resultat = service.supprimer_salle("C-999")
print(resultat)
#modif une salle
salle_update = Salle("C-999", "Salle de jeux", "Gym", 100)
message = service.modifier_salle(salle_update)
print(message)
#creer une salle
new_salle = Salle("C-999", "Salle etude", "Salon", 76)
message = service.ajouter_salle(new_salle)
print(message)

from views.view_salle import ViewSalle

app = ViewSalle()
app.mainloop()












