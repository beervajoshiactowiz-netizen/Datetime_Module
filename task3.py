from datetime import datetime,timedelta
def sun(year):

    d=datetime(year,1,1)
    print(d.weekday())
    d=d+timedelta(days=6-d.weekday())
    while d.year==year:
        d+=timedelta(days=7)
        print(d)
sun(2026)
