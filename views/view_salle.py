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
        self.lister_salles()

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
        self.cadreList = ctk.CTkFrame(self, corner_radius=10, width=400)
        self.cadreList.pack(pady=10, padx=10)

        self.treeList = ttk.Treeview(self.cadreList, columns=("code", "description", "categorie", "capacite"),
                                     show="headings")

        self.treeList.heading("code", text="CODE")
        self.treeList.heading("description", text="Description")
        self.treeList.heading("categorie", text="Catégorie")
        self.treeList.heading("capacite", text="Capacité")

        self.treeList.column("code", width=50)
        self.treeList.column("description", width=150)
        self.treeList.column("categorie", width=100)
        self.treeList.column("capacite", width=100)

        self.treeList.pack(expand=True, fill="both", padx=10, pady=10)
        self.treeList.bind("<<TreeviewSelect>>", self.remplir_champs)


    def lister_salles(self):
        self.treeList.delete(*self.treeList.get_children())
        liste = self.service_salle.recuperer_salles()
        for s in liste:
            self.treeList.insert("", "end", values=(s.code, s.description, s.categorie, s.capacite))

    def remplir_champs(self, event):
        selected = self.treeList.focus()
        values = self.treeList.item(selected, "values")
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
        self.lister_salles()

    def supprimer_salle(self):
        code = self.entry_code.get()
        resultat = self.service_salle.supprimer_salle(code)
        if resultat:
            messagebox.showinfo("Supprimer", "Salle supprimée avec succès")
        else:
            messagebox.showerror("Supprimer", "Erreur : Code non valide")
        self.lister_salles()

    def modifier_salle(self):
        salle = Salle(
            self.entry_code.get(),
            self.entry_description.get(),
            self.entry_categorie.get(),
            self.entry_capacite.get()
        )
        resultat, message = self.service_salle.modifier_salle(salle)  # ← unpack tuple
        if resultat:
            messagebox.showinfo("Modifier", message)
        else:
            messagebox.showerror("Modifier", message)
        self.lister_salles()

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


