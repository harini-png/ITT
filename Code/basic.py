bs=int(input("Enter the basic salary:"));
hra=0.2;
da=0.1;
if bs>=5000 and bs<=50000:
   gs = bs+hra+da;
   print("gross salary:",gs);
else:
   print("invalid");