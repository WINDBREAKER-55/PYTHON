#use else in exception handling ; again we have used it many times before but just for the sake of it
try :
    num = int(input("Enter a num"))
except ValueError:
    print("Enter appropriate value")
else:
    print(num)