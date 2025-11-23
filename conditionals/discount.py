import math 
amount = int(input("Enter the total amount of the things you have purchased ..!"))
finalprice = None

if amount >= 1000 :
    finalprice = math.ceil(amount - (amount*0.10))
    print("10% discount applied ..!, yay..!")
else :
    print("your shopping is less than 1000rs.\nso, no discount for you ")
    finalprice = amount
print("Amount you have to pay is ",finalprice)