total = 0

def writeFile(f, total):
     i = 0
     while True:
        nom = input(f"Nom de l'article numéro {i} - q pour quitter : ")
        if (nom.upper() == 'Q'):
            break

        prix = input('Prix , q pour quitter : ')

        if (prix.upper() == 'Q'):
            break

        prix = float(prix.replace(',', '.'))

    
        f.write(f"{nom}  {prix}\n")
        i +=1
        total +=prix
        
        
with open("ventes.txt", "w", encoding="utf-8") as f:
    writeFile(f, total)

print(f"\n Total des ventes : {total:.2f} TND")


