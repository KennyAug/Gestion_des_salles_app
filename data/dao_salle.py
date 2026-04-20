import json
import mysql.connector
from models.salle import Salle


class DataSalle:
    def get_connection(self):
        with open("./data/config.json", "r",encoding="utf-8") as j:
            config = json.load(j)
        connection = mysql.connector.connect(
            host=config["host"],
            user=config["user"],
            password=config["password"],
            database=config["database"]
        )
        return connection
    def insert_salle(self, salle):
        con = self.get_connection()
        crs = con.cursor()
        crs.execute("INSERT INTO salle (code, description, categorie, capacite)VALUES (%s, %s, %s, %s)",
                    (salle.code, salle.description, salle.categorie, salle.capacite)
        )
        con.commit()
        crs.close()
        con.close()
    def update_salle(self, salle):
        con = self.get_connection()
        crs = con.cursor()
        crs.execute(
            "UPDATE salle SET description = %s, categorie = %s, capacite = %s WHERE code = %s",
            (salle.description,  salle.categorie, salle.capacite, salle.code)
        )
        con.commit()
        crs.close()
        con.close()
    def delete_salle(self, code):
        con = self.get_connection()
        crs = con.cursor()
        crs.execute("DELETE FROM salle WHERE code = %s",
                    (code,)
        )
        con.commit()
        crs.close()
        con.close()

    def get_salle(self, code):
        con = self.get_connection()
        crs = con.cursor()
        crs.execute("SELECT * FROM salle WHERE code = %s", (code,))
        ligne = crs.fetchone()
        crs.close()
        con.close()
        if ligne:
            return Salle(ligne[0], ligne[1], ligne[2], ligne[3])
        else:
            return None
    def get_salles(self):
        con = self.get_connection()
        crs = con.cursor()
        crs.execute("SELECT * FROM salle")
        lignes = crs.fetchall()
        salles = []
        for l in lignes:
            s = Salle(l[0], l[1], l[2], l[3])
            salles.append(s)
        crs.close()
        con.close()
        return salles






