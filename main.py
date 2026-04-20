
from models.salle import Salle
from data.dao_salle import DataSalle
data_salle = DataSalle()

s1 = Salle("C-234", "Salle Informatique", "Laboratoire", 67)
s2 = Salle("C-667", "Salle de conférence", "Auditorium", 200)
s3 = Salle("T-244","Salle de sport", "Gymnasium", 50 )
data_salle.insert_salle(s1)
data_salle.insert_salle(s2)
data_salle.insert_salle(s3)
data_salle.delete_salle(s1.code)

modifier = Salle(code="C-667", description="Salle de classe", categorie="Amphitheatre", capacite=150)
data_salle.update_salle(modifier)

chercher = data_salle.get_salle("T-244")
if chercher:
    print(chercher)
else:
    print("Salle inexistante")

salles = data_salle.get_salles()
for salle in salles:
    print(salle)








