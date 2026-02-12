from datetime import datetime,timedelta

birthdate=datetime(2027,4,12)
today=datetime.now()


if (today.month,today.year)< (birthdate.month,birthdate.year):
    print("wrong birthdate")
else:
    age = today.year - birthdate.year
    print(age)







