from datetime import datetime,timedelta
d=datetime.now()
days=5
for i in range(1,days+1):
    n=d+timedelta(days=i)
    print(n)