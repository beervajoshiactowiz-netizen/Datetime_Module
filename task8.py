from datetime import datetime
p=datetime(2026,4,2)
print(p)
d=datetime.now()
n=d.isocalendar()
print(n)
print(n.week)