actualamount=float(input("Enter the amount of Actual Price: "))
sellingamount=float(input("Enter the amount you are selling for: "))
if sellingamount>actualamount:
    amount=sellingamount-actualamount
    print("Total profit= {0}".format(amount))
else:
    print("No Profit!!")
