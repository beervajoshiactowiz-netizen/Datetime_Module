from datetime import datetime
a="22 January, 2020"
print("String representing time:",a)
date1=datetime.strptime(a,"%d %B, %Y")
print(date1.timetuple())
b="04/11/15 11:55:23"
print("String representing time:",b)
date2=datetime.strptime(b,"%x %X")
print(date2.timetuple())
