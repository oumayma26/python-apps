def check_city(inputCity: str):
    location = 'Not found'
    for city in cities:
        if (inputCity.upper() == city['name'].upper()):
            location = city['location']
    return location

cities = [
    {'name': 'Tunis', 'location': 'Nord'},
    {'name': 'Bizerte', 'location': 'Nord'},
    {'name': 'Ariana', 'location': 'Nord'},
    {'name': 'Sfax', 'location': 'Center'},
    {'name': 'Sousse', 'location': 'Center'},
    {'name': 'Kairaouan', 'location': 'Center'},
    {'name': 'Gabes', 'location': 'Sud'},
    {'name': 'Medenine', 'location': 'Sud'},
    {'name': 'Tataouine', 'location': 'Sud'}
]



inputCity = input('Enter your city')
print('Your city', check_city(inputCity))
