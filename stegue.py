def saisir_kilowatt():
    while True:
        valeur = input("Entrez le nombre de kilowatts consommés : ")
        try:
            valeur = valeur.replace(',', '.')
            kw = float(valeur)
            if kw >= 0:
                return kw
            else:
                print("Veuillez entrer une valeur positive.")
        except ValueError:
            print("Entrée invalide ! Veuillez entrer un nombre.")

def tarif_kwh(kw):
    match kw:
        case k if k < 100:
            return kw * 0.18 
        case k if 100 <= k < 200:
            return kw * 0.23
        case k if k >= 200:
            return  kw * 0.28 
        case _:
            return "Valeur inconnue"


kw = saisir_kilowatt()
print("Vous devez payer ", round(tarif_kwh(kw), 2), 'TN')
