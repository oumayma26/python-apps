from datetime import datetime, timedelta

def annee_prochaine():
    this_year = datetime.now().year
    return this_year + 1

next_year = datetime(annee_prochaine(), 1 , 1 , 0 , 0, 0)

now = datetime(
    datetime.now().year,
    datetime.now().month,
    datetime.now().day,
    datetime.now().hour,
    datetime.now().minute,
    datetime.now().second
)

diff = next_year - now

if (diff > timedelta(0)):
    print(diff)
else:
    print('The day has already passed')