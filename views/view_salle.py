import customtkinter as ctk
from tkinter import ttk, messagebox
from services.service_salle import ServiceSalle
from models.salle import Salle

class ViewSalle(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.service_salle = ServiceSalle()
        self.title("Gestion des Salles")
        self.geometry("600x270")

        self.creer_frame_informations()
        self.creer_frame_actions()
        self.creer_frame_liste()
        self.charger_salles()

    def creer_frame_informations(self):
        self.frame_info = ctk.CTkFrame(self)
        self.frame_info.pack(pady=10, padx=10, fill="x")

        ctk.CTkLabel(self.frame_info, text="Code salle :").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.entry_code = ctk.CTkEntry(self.frame_info)
        self.entry_code.grid(row=0, column=1, padx=10, pady=5)

        ctk.CTkLabel(self.frame_info, text="Description :").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.entry_description = ctk.CTkEntry(self.frame_info)
        self.entry_description.grid(row=1, column=1, padx=10, pady=5)

        ctk.CTkLabel(self.frame_info, text="Catégorie :").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.entry_categorie = ctk.CTkEntry(self.frame_info)
        self.entry_categorie.grid(row=2, column=1, padx=10, pady=5)

        ctk.CTkLabel(self.frame_info, text="Capacité :").grid(row=3, column=0, padx=10, pady=5, sticky="w")
        self.entry_capacite = ctk.CTkEntry(self.frame_info)
        self.entry_capacite.grid(row=3, column=1, padx=10, pady=5)

    def creer_frame_actions(self):
        self.frame_actions = ctk.CTkFrame(self)
        self.frame_actions.pack(pady=10, padx=10, fill="x")

        self.btn_ajouter = ctk.CTkButton(self.frame_actions, text="Ajouter", command=self.ajouter_salle)
        self.btn_ajouter.grid(row=0, column=0, padx=10, pady=5)

        self.btn_modifier = ctk.CTkButton(self.frame_actions, text="Modifier", command=self.modifier_salle)
        self.btn_modifier.grid(row=0, column=1, padx=10, pady=5)

        self.btn_supprimer = ctk.CTkButton(self.frame_actions, text="Supprimer", command=self.supprimer_salle)
        self.btn_supprimer.grid(row=0, column=2, padx=10, pady=5)

        self.btn_rechercher = ctk.CTkButton(self.frame_actions, text="Rechercher", command=self.rechercher_salle)
        self.btn_rechercher.grid(row=0, column=3, padx=10, pady=5)

    def creer_frame_liste(self):
        self.frame_liste = ctk.CTkFrame(self)
        self.frame_liste.pack(pady=10, padx=10, fill="both", expand=True)

        self.treeview = ttk.Treeview(
            self.frame_liste,
            columns=("code", "description", "categorie", "capacite"),
            show="headings"
        )
        self.treeview.heading("code", text="Code")
        self.treeview.heading("description", text="Description")
        self.treeview.heading("categorie", text="Catégorie")
        self.treeview.heading("capacite", text="Capacité")
        self.treeview.pack(fill="both", expand=True)

        self.treeview.bind("<<TreeviewSelect>>", self.remplir_champs)

    def charger_salles(self):
        for row in self.treeview.get_children():
            self.treeview.delete(row)
        salles = self.service_salle.recuperer_salles()
        for salle in salles:
            self.treeview.insert("", "end", values=(salle.code, salle.description, salle.categorie, salle.capacite))

    def remplir_champs(self, event):
        selected = self.treeview.focus()
        values = self.treeview.item(selected, "values")
        if values:
            self.entry_code.delete(0, "end")
            self.entry_code.insert(0, values[0])
            self.entry_description.delete(0, "end")
            self.entry_description.insert(0, values[1])
            self.entry_categorie.delete(0, "end")
            self.entry_categorie.insert(0, values[2])
            self.entry_capacite.delete(0, "end")
            self.entry_capacite.insert(0, values[3])

    def ajouter_salle(self):
        salle = Salle(
            self.entry_code.get(),
            self.entry_description.get(),
            self.entry_categorie.get(),
            self.entry_capacite.get()
        )
        resultat, message = self.service_salle.ajouter_salle(salle)
        messagebox.showinfo("Ajouter", message)
        self.charger_salles()

    def supprimer_salle(self):
        code = self.entry_code.get()
        resultat = self.service_salle.supprimer_salle(code)
        if resultat:
            messagebox.showinfo("Supprimer", "Salle supprimée avec succès")
        else:
            messagebox.showerror("Supprimer", "Erreur : Code non valide")
        self.charger_salles()

    def modifier_salle(self):
        salle = Salle(
            self.entry_code.get(),
            self.entry_description.get(),
            self.entry_categorie.get(),
            self.entry_capacite.get()
        )
        resultat = self.service_salle.modifier_salle(salle)
        if resultat:
            messagebox.showinfo("Modifier", "Salle modifiée avec succès")
        else:
            messagebox.showerror("Modifier", "Erreur lors de la modification")
        self.charger_salles()

    def rechercher_salle(self):
        code = self.entry_code.get()
        salle = self.service_salle.rechercher_salle(code)
        if salle:
            self.entry_description.delete(0, "end")
            self.entry_description.insert(0, salle.description)
            self.entry_categorie.delete(0, "end")
            self.entry_categorie.insert(0, salle.categorie)
            self.entry_capacite.delete(0, "end")
            self.entry_capacite.insert(0, salle.capacite)
        else:
            messagebox.showerror("Rechercher", "Salle non trouvée")