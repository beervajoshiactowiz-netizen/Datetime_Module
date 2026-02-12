from datetime import datetime, timedelta

def find_day(mon,year):
    next_mon=datetime(year,mon+1,1)
    print(next_mon)
    last=next_mon-(timedelta(days=1))
    print(last)
find_day(2,2026)