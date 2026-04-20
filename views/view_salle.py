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

