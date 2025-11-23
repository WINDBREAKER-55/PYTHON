#Handle invalid input (non-numeric value).
try :
    num = int(input("Enter a number to get its square"))
    num = num*num
except ValueError:
    print("Enter a number bozo not a alphabet or symobols mf..!")
else:
    print("square = ",num)