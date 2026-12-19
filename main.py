import customtkinter as ctk
from tkinter import messagebox

# Configuration générale
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class FinanceApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Personal Account - Gestion financière")
        self.geometry("1100x700")
        self.minsize(900, 600)

        # Couleurs
        self.bg_color = "#10141F"
        self.sidebar_color = "#171D2B"
        self.card_color = "#1E2638"
        self.blue = "#2684FF"
        self.green = "#00C897"
        self.red = "#FF5C70"

        self.configure(fg_color=self.bg_color)

        # Layout principal
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_main_area()

        self.show_dashboard()

    # SIDEBAR
    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=230,
            corner_radius=0,
            fg_color=self.sidebar_color
        )

        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)

        # Logo / Nom
        ctk.CTkLabel(
            self.sidebar,
            text="PERSONAL\nACCOUNT",
            font=("Arial", 22, "bold"),
            text_color=self.blue
        ).pack(pady=(35, 45))

        # Navigation
        self.create_nav_button("Dashboard", self.show_dashboard)
        self.create_nav_button("Enregistrer recette", self.show_recette)
        self.create_nav_button("Enregistrer dépense", self.show_depense)

        ctk.CTkLabel(
            self.sidebar,
            text="GESTION FINANCIÈRE",
            font=("Arial", 10),
            text_color="gray"
        ).pack(side="bottom", pady=25)

    def create_nav_button(self, text, command):

        button = ctk.CTkButton(
            self.sidebar,
            text=text,
            height=45,
            corner_radius=8,
            anchor="w",
            fg_color="transparent",
            hover_color="#293750",
            font=("Arial", 13),
            command=command
        )

        button.pack(fill="x", padx=15, pady=6)

    # ZONE PRINCIPALE
    def create_main_area(self):

        self.main_frame = ctk.CTkFrame(
            self,
            fg_color=self.bg_color,
            corner_radius=0
        )

        self.main_frame.grid(row=0, column=1, sticky="nsew")

        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(0, weight=1)

    # NETTOYER LA PAGE
    def clear_page(self):

        for widget in self.main_frame.winfo_children():
            widget.destroy()

    # DASHBOARD
    def show_dashboard(self):

        self.clear_page()

        content = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        content.pack(fill="both", expand=True, padx=35, pady=30)

        # Titre
        ctk.CTkLabel(
            content,
            text="Dashboard",
            font=("Arial", 30, "bold")
        ).pack(anchor="w")

        ctk.CTkLabel(
            content,
            text="Vue générale de votre situation financière",
            text_color="gray",
            font=("Arial", 13)
        ).pack(anchor="w", pady=(5, 30))

        # Cartes statistiques
        cards_frame = ctk.CTkFrame(
            content,
            fg_color="transparent"
        )

        cards_frame.pack(fill="x")

        cards_frame.grid_columnconfigure(
            (0, 1), weight=1
        )

        self.create_card(
            cards_frame,
            "Recettes journalières",
            "0 Ar",
            self.green,
            0, 0
        )

        self.create_card(
            cards_frame,
            "Recettes annuelles",
            "0 Ar",
            self.green,
            0, 1
        )

        self.create_card(
            cards_frame,
            "Dépenses journalières",
            "0 Ar",
            self.red,
            1, 0
        )

        self.create_card(
            cards_frame,
            "Dépenses annuelles",
            "0 Ar",
            self.red,
            1, 1
        )

        # Zone inférieure
        bottom = ctk.CTkFrame(
            content,
            fg_color=self.card_color,
            corner_radius=12
        )

        bottom.pack(fill="both", expand=True, pady=25)

        ctk.CTkLabel(
            bottom,
            text="Activités récentes",
            font=("Arial", 18, "bold")
        ).pack(anchor="w", padx=20, pady=20)

        ctk.CTkLabel(
            bottom,
            text="Aucune transaction enregistrée pour le moment.",
            text_color="gray"
        ).pack(anchor="w", padx=20)

    # CARTES STATISTIQUES
    def create_card(self, parent, title, value, color, row, column):

        card = ctk.CTkFrame(
            parent,
            fg_color=self.card_color,
            corner_radius=12,
            height=135
        )

        card.grid(
            row=row,
            column=column,
            padx=8,
            pady=8,
            sticky="ew"
        )

        card.grid_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 13),
            text_color="gray"
        ).pack(anchor="w", padx=20, pady=(20, 10))

        ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 25, "bold"),
            text_color=color
        ).pack(anchor="w", padx=20)

    # PAGE RECETTE
    def show_recette(self):

        self.show_transaction_form("Enregistrer une recette", self.green)

    # PAGE DEPENSE
    def show_depense(self):

        self.show_transaction_form("Enregistrer une dépense", self.red)

    # FORMULAIRE
    def show_transaction_form(self, title, color):

        self.clear_page()

        content = ctk.CTkFrame(
            self.main_frame,
            fg_color="transparent"
        )

        content.pack(fill="both", expand=True, padx=40, pady=35)

        ctk.CTkLabel(
            content,
            text=title,
            font=("Arial", 28, "bold"),
            text_color=color
        ).pack(anchor="w", pady=(0, 30))

        form = ctk.CTkFrame(
            content,
            fg_color=self.card_color,
            corner_radius=12
        )

        form.pack(fill="x", padx=5, pady=5)

        form.pack_propagate(False)
        form.configure(height=400)

        ctk.CTkLabel(
            form,
            text="Montant (Ar)",
            font=("Arial", 14)
        ).pack(anchor="w", padx=25, pady=(25, 5))

        amount = ctk.CTkEntry(
            form,
            placeholder_text="Ex : 50000",
            height=40
        )

        amount.pack(fill="x", padx=25)

        ctk.CTkLabel(
            form,
            text="Description",
            font=("Arial", 14)
        ).pack(anchor="w", padx=25, pady=(20, 5))

        description = ctk.CTkEntry(
            form,
            placeholder_text="Description de la transaction",
            height=40
        )

        description.pack(fill="x", padx=25)

        ctk.CTkLabel(
            form,
            text="Catégorie",
            font=("Arial", 14)
        ).pack(anchor="w", padx=25, pady=(20, 5))

        category = ctk.CTkComboBox(
            form,
            values=[
                "Salaire",
                "Commerce",
                "Transport",
                "Alimentation",
                "Autre"
            ],
            height=40
        )

        category.pack(fill="x", padx=25)

        def save_transaction():

            if not amount.get() or not description.get():
                messagebox.showwarning(
                    "Attention",
                    "Veuillez remplir les champs obligatoires."
                )
                return

            try:
                value = float(amount.get())

                if value <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Erreur",
                    "Veuillez saisir un montant positif valide."
                )
                return

            messagebox.showinfo(
                "Information",
                "Formulaire validé !\n"
                "La sauvegarde en base de données sera ajoutée ensuite."
            )

            amount.delete(0, "end")
            description.delete(0, "end")

        ctk.CTkButton(
            form,
            text="Enregistrer",
            height=45,
            fg_color=color,
            hover_color=color,
            command=save_transaction
        ).pack(padx=25, pady=30, fill="x")


# LANCEMENT DE L'APPLICATION
if __name__ == "__main__":

    app = FinanceApp()
    app.mainloop()