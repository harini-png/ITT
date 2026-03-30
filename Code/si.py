p=int(input("Enter the value:"));
r=int(input("Enter the value:"));
t=int(input("Enter the value:"));
if (p>=1 and p<=100000) or (r>=1 and r<=20) or (t>=1 and t<=10):
   si=(p*r*t)/100;
   print("simple interest:",si);
else:
   print("invalid");