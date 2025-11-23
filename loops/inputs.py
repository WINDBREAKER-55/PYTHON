#take non stop inputs from users untill user says "Exit"
print("Enter 0 to exit the addition process ..!")
temp = 0
val =0
while True :
    val = int(input("Enter a number"))
    if val == 0 :
        break
    temp = temp + val
print("Total is ",temp)
