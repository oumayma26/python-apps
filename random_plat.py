import random

plats= ['ma9rouna', 'mlewi', 'Ija', 'Mlou5ia', 'Tajine', 'koskssi', 'Kafteji', 'nwaser' ]

indice = random.randint(0, len(plats))
plat_system = plats[indice -1]

while True:
    input_plat = input('Devine le plat du jour')

    if (input_plat.upper() == plat_system.upper()):
        print('Oui le plat du jour est ', input_plat.upper())
        break
