num1=int(input("Enter a number:"));
num2=int(input("Enter a number:"));
num3=int(input("Enter a number:"));
if num1>num2 and num1>num3:
   print("the first number is larger");
elif num2>num1 and num2>num3:
   print("the second number is larger");
elif num3>num1 and num3>num2:
   print("the third number is larger");
else:
   print("invalid");
