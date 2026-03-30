d1=input("Enter the start date and time:")
d2=input("Enter the end date and time:")
l1=d1.split(" ")
l2=d2.split(" ")
time=l1[1].split(":")
yr=int(l1[0][6:10])
mon=int(l1[0][3:4])
day=int(l1[0][0:1])
if yr<2000 or yr>2100:
   print("invalid year")
if mon<1 or mon>12:
   print("invalid month")
if day<1 or day>31:
   print("invalid day")
if int(time[0])<0 or int(time[0])>24:
   print("Invalid time")
for i in time[1:2]:
   if int(i)<0 or int(i)>60:
      print("invalid time")
