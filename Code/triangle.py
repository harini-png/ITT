a=int(input("enter side 1:"));
b=int(input("enter side 2:"));
c=int(input("enter side 3:"));
if a + b > c and a + c > b and b + c > a:
   print("the slide form a valid triangle.")
else:
   print("the slides do not form a valid triangle.")
