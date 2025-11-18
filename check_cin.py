def check_cin_number(value: str):
    condition_1 = len(value) == 8
    condition_2 = True
    for character in value: 
        if not character.isdigit():
            condition_2 = False
            break

    condition_3 = value.startswith('0') or value.startswith('1')

    return condition_1 and condition_2 and condition_3


val = input('Enter CIN value : ')
print (check_cin_number(val))