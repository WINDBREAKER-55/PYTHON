import re 
#function to validate user 
def validate_username(username):
    #username between 6-16 characters, alphanumeric only
    return bool(re.fullmatch(r'[A-Za-z0-9]{6,16}',username))
#function to validate password
def validate_password(password):
    #password rules 
    #length 6 to 20 characters 
    # atleast one uppercase,lowercase,digit,special symbol
    pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[$@#%])[a-zA-Z\d$@#%]{6,20}$'
    return bool(re.fullmatch(pattern,password))
#input from user
username = input("Enter a username ..!")
password = input("Enter a password ..!")
#validation 
if(validate_username(username)):
    if(validate_password(password)):
        print("Username and password are valid ..!")
    else:
        print("Invalid password")
        print("A password should atleast contain one uppercase,lowercase,digit,symbol")
        print("A passwords length should be from 6 to 20")
else :
    print("Invalid Username")
    print("Username should be from 6-16 character and only alphanumeric")
