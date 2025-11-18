import os

# Nombre total de places
TOTAL_PLACES = 10

# Fichier pour sauvegarder les réservations
BOOKING_FILE = "booking.txt"

# Charger les réservations existantes
def load_reservations():
    if not os.path.exists(BOOKING_FILE):
        return []
    with open(BOOKING_FILE, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines()]

# Sauvegarder les réservations
def save_reservations(reservations):
    with open(BOOKING_FILE, "w", encoding="utf-8") as f:
        for res in reservations:
            f.write(res + "\n")

# Afficher les places disponibles
def show_available(reservations):
    reserved_count = len(reservations)
    available = TOTAL_PLACES - reserved_count
    print(f"\n✅ Places réservées : {reserved_count}")
    print(f"✅ Places disponibles : {available}\n")

# Faire une réservation
def book_place(reservations):
    if len(reservations) >= TOTAL_PLACES:
        print("❌ Plus de places disponibles !")
        return reservations
    
    name = input("Entrez votre nom : ")
    if name in reservations:
        print("⚠️ Vous avez déjà réservé !")
    else:
        reservations.append(name)
        save_reservations(reservations)
        print(f"✅ Réservation confirmée pour {name}")
    return reservations

# Afficher toutes les réservations
def list_reservations(reservations):
    if not reservations:
        print("Aucune réservation pour le moment.")
    else:
        print("\n📜 Liste des réservations :")
        for i, name in enumerate(reservations, start=1):
            print(f"{i}. {name}")

# Menu principal
def booking_system():
    reservations = load_reservations()
    
    while True:
        print("\n--- MENU BOOKING ---")
        print("1. Voir les places disponibles")
        print("2. Réserver une place")
        print("3. Voir la liste des réservations")
        print("4. Quitter")

        choix = input("Votre choix : ")
        
        if choix == "1":
            show_available(reservations)
        elif choix == "2":
            reservations = book_place(reservations)
        elif choix == "3":
            list_reservations(reservations)
        elif choix == "4":
            print("👋 Merci, à bientôt !")
            break
        else:
            print("❌ Choix invalide, réessayez.")

booking_system()
