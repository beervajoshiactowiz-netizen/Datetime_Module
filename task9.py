from datetime import datetime,timezone

d=datetime.now(timezone.utc).astimezone()
n=d.isoformat()

print(d)
print(n)