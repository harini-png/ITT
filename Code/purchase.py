purchase_amount=float(input("Enter th e purchase amount :"))
discount=0.0
if purchase_amount>=5000:
   discount=0.20
elif purchase_amount>=3000:
   discount=0.10
else:
   discounr=0.0
   final_price=purchase_amount*(1-discount)
   print(f"original amount:rs{purchase_amount:.2f}")
   print(f"discount applied:{discount*100}%")
   print(f"final payable amount:rs{final_price:.2f}")
