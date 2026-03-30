t=int(input("Enter the no.of testcase:"))
for i in range(t):
   a=int(input("Enter the start day date:"))
   b=int(input("Enter the start day month:"))
   c=int(input("Enter the start day year:"))
   d=int(input("Enter the start day time:"))
   f=int(input("Enter the end day date:"))
   g=int(input("Enter the end day month:"))
   h=int(input("Enter the end day year:"))
   i=int(input("Enter the end day time:"))
   if d>i:
      print("INVALID")
   else:
      print(d-i)
