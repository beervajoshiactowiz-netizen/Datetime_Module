from datetime import datetime,timedelta
d=datetime(2026,1,1)
for i in range(12):
    d+=timedelta(days=20)
    print(d)
