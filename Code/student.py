mark1=int(input("Enter the value:"));
mark2=int(input("Enter the value:"));
mark3=int(input("Enter the value:"));
if (mark1>=0 and mark1<=100) or(mark2>=0 and mark2<=100) or (mark3>=0 and mark3<=100):
   total=mark1+mark2+mark3;
   average=total/3;
   print("total mark:",total);
   print("average mark:",average);
else:
   print("invalid:");