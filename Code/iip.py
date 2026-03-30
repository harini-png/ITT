l=int(input("Enter the no of test case:"))
ip=str(input("Enter the ip address:"))
   l=ip.split('.')
   for int i in l:
     if int i>0 and int i<255:
        print("Valid")
     else:
        print("Invalid")
