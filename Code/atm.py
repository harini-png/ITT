balance = int(input("Enter your balance:"));
amount = int(input("ENter amount to withdraw:"));
if balance>0 and amount<=balance:
   balance-=amount;
   print("the withdrawal amount is :",amount);
else:
   print("you have insufficient balance in your account");