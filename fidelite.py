def offre_cofe():
    nb_coffe = 0
    while True:
        cafe = input('Taper c pour coffe , q pour quitter : ')

        if (cafe.upper() == 'C' or cafe.upper() == 'Q'):

            if (cafe.upper() == 'C' ):
                nb_coffe = nb_coffe + 1
                print('Café numero ', nb_coffe , 'commandé')

                if (nb_coffe >= 10):
                    print('Nombre de café gratuit : ' ,int(nb_coffe / 10))

            else:
                break;
        else:
            print('Taper c ou q ! ')
            
    
offre_cofe()