from pymongo import MongoClient

# Connexion à MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["bibliotheque"]
collection = db["livres"]

# ---------------------------
# Ajouter un livre
# ---------------------------
def ajouter_livre(titre, auteur, annee, image_path=None):
    livre = {
        "titre": titre,
        "auteur": auteur,
        "annee": annee,
    }
    
    db.livres.insert_one(livre)


# ---------------------------
# Afficher tous les livres
# ---------------------------
def afficher_livres():
    """Retourne tous les livres dans la base de données."""
    return list(collection.find())

# ---------------------------
# Supprimer un livre
# ---------------------------
def supprimer_livre(livre_id):
    """Supprime un livre par son ID."""
    collection.delete_one({"_id": livre_id})

# ---------------------------
# Mettre à jour un livre
# ---------------------------
def mettre_a_jour_livre(livre_id, titre, auteur, annee):
    """Met à jour les informations d'un livre."""
    collection.update_one(
        {"_id": livre_id},
        {"$set": {"titre": titre, "auteur": auteur, "annee": annee}}
    )

# ---------------------------
# Rechercher des livres
# ---------------------------
def rechercher_livres(critere, valeur):
    """Recherche les livres selon un critère (titre, auteur, année)."""
    query = {critere: {"$regex": valeur, "$options": "i"}}  
    return list(collection.find(query))
