#handle a file not found error
try :
    with open('dfhsdfkj.txt','r') as file:
        coneten = dfhsdfkj.txt.read()
except FileNotFoundError:
    print("The file you are looking for has not been found. please , try again..!")
else:
    print(content)