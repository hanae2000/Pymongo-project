from tkinter import Tk, Toplevel, ttk, messagebox
from bson.objectid import ObjectId
from db import ajouter_livre, afficher_livres, supprimer_livre, mettre_a_jour_livre, rechercher_livres

# ---------------------------
# Fonction pour vérifier les identifiants
# ---------------------------
def verifier_identifiants(username, password):
    return username == "admin" and password == "password"

# ---------------------------
# Fonction pour afficher les livres dans le tableau
# ---------------------------
def afficher(table):
    for row in table.get_children():
        table.delete(row)

    livres = afficher_livres()
    for livre in livres:
        table.insert("", "end", values=(str(livre["_id"]), livre["titre"], livre["auteur"], livre["annee"]))

# ---------------------------
# Fonction pour gérer la recherche
# ---------------------------
def rechercher(combo_recherche, entry_recherche, table):
    critere = combo_recherche.get()
    valeur = entry_recherche.get()

    if critere and valeur:
        livres = rechercher_livres(critere, valeur)
        for row in table.get_children():
            table.delete(row)
        for livre in livres:
            table.insert("", "end", values=(str(livre["_id"]), livre["titre"], livre["auteur"], livre["annee"]))
    else:
        messagebox.showwarning("Erreur", "Veuillez sélectionner un critère et entrer une valeur.")

# ---------------------------
# Fonction pour gérer la suppression
# ---------------------------
def supprimer(table):
    selected_item = table.selection()
    if not selected_item:
        messagebox.showwarning("Erreur", "Veuillez sélectionner un livre à supprimer.")
        return

    item = table.item(selected_item)
    livre_id = item["values"][0]

    supprimer_livre(ObjectId(livre_id))
    table.delete(selected_item)
    messagebox.showinfo("Succès", "Livre supprimé avec succès !")

# ---------------------------
# Fonction pour gérer l'ajout
# ---------------------------
def ajouter(entry_titre, entry_auteur, entry_annee, table):
    titre = entry_titre.get()
    auteur = entry_auteur.get()
    annee = entry_annee.get()

    if titre and auteur and annee:
        ajouter_livre(titre, auteur, annee)
        messagebox.showinfo("Succès", "Livre ajouté avec succès !")
        entry_titre.delete(0, "end")
        entry_auteur.delete(0, "end")
        entry_annee.delete(0, "end")
        afficher(table)
    else:
        messagebox.showwarning("Erreur", "Tous les champs sont obligatoires.")

# ---------------------------
# Fonction pour gérer la mise à jour
# ---------------------------
def mettre_a_jour(table, entry_titre, entry_auteur, entry_annee):
    selected_item = table.selection()
    if not selected_item:
        messagebox.showwarning("Erreur", "Veuillez sélectionner un livre à mettre à jour.")
        return

    item = table.item(selected_item)
    livre_id = item["values"][0]
    titre = entry_titre.get()
    auteur = entry_auteur.get()
    annee = entry_annee.get()

    if titre and auteur and annee:
        mettre_a_jour_livre(ObjectId(livre_id), titre, auteur, annee)
        messagebox.showinfo("Succès", "Livre mis à jour avec succès !")
        entry_titre.delete(0, "end")
        entry_auteur.delete(0, "end")
        entry_annee.delete(0, "end")
        afficher(table)
    else:
        messagebox.showwarning("Erreur", "Tous les champs doivent être remplis.")

# ---------------------------
# Fonction pour afficher la fenêtre principale après connexion
# ---------------------------
def ouvrir_fenetre_principale():
    def se_deconnecter():
        app.destroy()
        login()

    app = Toplevel()
    app.title("Gestion de Bibliothèque")
    app.geometry("1500x800")
    app.configure(background="#ffe4e1")

    style = ttk.Style(app)
    style.theme_use("default")
    style.configure("TButton", background="#333333", foreground="white", font=("Arial", 12, "bold"))
    style.map("TButton", background=[("active", "#555555")])
    style.configure("TLabel", background="#ffe4e1", foreground="black", font=("Arial", 12))
    style.configure("Treeview", font=("Arial", 10), rowheight=25, background="#f8f8f8", foreground="black", fieldbackground="#f8f8f8")
    style.configure("Treeview.Heading", font=("Arial", 12, "bold"), background="#333333", foreground="white")

    # Styles pour les boutons colorés
    style.configure("Danger.TButton", foreground="white", font=("Arial", 12, "bold"))
    style.map("Danger.TButton", background=[("active", "darkred"), ("!active", "red")])

    style.configure("Success.TButton", foreground="white", font=("Arial", 12, "bold"))
    style.map("Success.TButton", background=[("active", "darkgreen"), ("!active", "green")])

    style.configure("Info.TButton", foreground="white", font=("Arial", 12, "bold"))
    style.map("Info.TButton", background=[("active", "darkblue"), ("!active", "blue")])

    # Barre en haut avec le bouton "Se déconnecter"
    frame_top = ttk.Frame(app, style="TFrame")
    frame_top.pack(fill="x", pady=10)

    ttk.Label(frame_top, text="Gestion de Bibliothèque", font=("Arial", 20, "bold"), background="#333333", foreground="white", anchor="center").pack(side="left", padx=20)

    btn_deconnexion = ttk.Button(frame_top, text="Se déconnecter", command=se_deconnecter)
    btn_deconnexion.pack(side="right", padx=20)

    

    # Champs d'entrée
    frame_centrale = ttk.Frame(app)
    frame_centrale.pack(expand=True)

    ttk.Label(frame_centrale, text="Titre :").grid(row=0, column=0, padx=10, pady=10, sticky="e")
    entry_titre = ttk.Entry(frame_centrale, width=50)
    entry_titre.grid(row=0, column=1, padx=10, pady=10)

    ttk.Label(frame_centrale, text="Auteur :").grid(row=1, column=0, padx=10, pady=10, sticky="e")
    entry_auteur = ttk.Entry(frame_centrale, width=50)
    entry_auteur.grid(row=1, column=1, padx=10, pady=10)

    ttk.Label(frame_centrale, text="Année :").grid(row=2, column=0, padx=10, pady=10, sticky="e")
    entry_annee = ttk.Entry(frame_centrale, width=50)
    entry_annee.grid(row=2, column=1, padx=10, pady=10)

    frame_boutons = ttk.Frame(frame_centrale)
    frame_boutons.grid(row=3, column=0, columnspan=2, pady=20, sticky="n", padx=10)

    btn_ajouter = ttk.Button(frame_boutons, text="Ajouter", style="Success.TButton", command=lambda: ajouter(entry_titre, entry_auteur, entry_annee, table))
    btn_ajouter.grid(row=0, column=0, padx=10, pady=10)

    btn_mettre_a_jour = ttk.Button(frame_boutons, text="Modifier", style="Info.TButton", command=lambda: mettre_a_jour(table, entry_titre, entry_auteur, entry_annee))
    btn_mettre_a_jour.grid(row=0, column=1, padx=10, pady=10)

    btn_supprimer = ttk.Button(frame_boutons, text="Supprimer", style="Danger.TButton", command=lambda: supprimer(table))
    btn_supprimer.grid(row=0, column=2, padx=10, pady=10)

    combo_recherche = ttk.Combobox(frame_centrale, values=["titre", "auteur", "annee"], state="readonly")
    combo_recherche.grid(row=4, column=0, padx=10, pady=10)
    combo_recherche.set("Critère")

    entry_recherche = ttk.Entry(frame_centrale, width=50)
    entry_recherche.grid(row=4, column=1, padx=10, pady=10)

    btn_rechercher = ttk.Button(frame_centrale, text="Rechercher", command=lambda: rechercher(combo_recherche, entry_recherche, table))
    btn_rechercher.grid(row=4, column=2, padx=10, pady=10)

    ttk.Button(frame_centrale, text="Afficher", command=lambda: afficher(table)).grid(row=5, column=0, columnspan=4, pady=20)

    table = ttk.Treeview(app, columns=("ID", "Titre", "Auteur", "Année"), show="headings")
    table.heading("ID", text="ID")
    table.heading("Titre", text="Titre")
    table.heading("Auteur", text="Auteur")
    table.heading("Année", text="Année")
    table.pack(expand=True, fill="both", padx=20, pady=10)

    afficher(table)

# ---------------------------
# Fonction pour la fenêtre de connexion
# ---------------------------
def login():
    def verifier():
        username = entry_username.get()
        password = entry_password.get()

        if verifier_identifiants(username, password):
            messagebox.showinfo("Succès", "Connexion réussie !")
            root.withdraw()
            ouvrir_fenetre_principale()
        else:
            messagebox.showerror("Erreur", "Nom d'utilisateur ou mot de passe incorrect.")

    root = Tk()
    root.title("Connexion")
    root.geometry("400x300")
    root.configure(background="#ffe4e1")

    ttk.Label(root, text="Nom d'utilisateur :", background="#ffe4e1", foreground="black", font=("Arial", 12)).pack(pady=10)
    entry_username = ttk.Entry(root, width=30)
    entry_username.pack(pady=10)

    ttk.Label(root, text="Mot de passe :", background="#ffe4e1", foreground="black", font=("Arial", 12)).pack(pady=10)
    entry_password = ttk.Entry(root, show="*", width=30)
    entry_password.pack(pady=10)

    ttk.Button(root, text="Se connecter", command=verifier).pack(pady=20)

    root.mainloop()

login()
