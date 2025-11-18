t= []

def invites():
    while True:
        new = input('Nouveau invite , q pour quitter : ')

        if (new.upper() != 'Q'):
            t.append(new)
        else: break

invites()

print('Nombre total des invités: ', len(t))
t.sort()
print('La liste des invites: \n', t)
plus_long = max(t, key=len)
print("Le nom le plus long est :", plus_long)
