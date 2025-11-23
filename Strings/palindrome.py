#check whether the given string is palindrome or not 
s = input("Enter a string ")
rev = s[::-1]

if s==rev :
    print("Yes, String is a palindrome")
else :
    print("String is not palindrome")