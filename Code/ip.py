␦
   ip=str(input("Enter the ip address:"))
   l=ip.split('.')
   for int i in range(l):
     if i>0 and i<255:
        print("Valid")
     else:
        print("Invalid")
