#convert the string to uppercase without using .upper function 

s = input("Enter a string ..!")
up_s = ""
for char in s :
    if 'a'<= char <= 'z':
        up_s = up_s + chr(ord(char)-32) 
        #chr function converts ascii to chracters. e.g., chr(65)="A"
        #ord function converts characters and symbols into ascii. e.g., ord("A")=65
    else :
        up_s = up_s+char

print("The uppercase string =",up_s)   