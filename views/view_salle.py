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
