english = int(input("Enter your english marks ..!"))
maths = int(input("Enter your maths marks ..!"))
science = int(input("Enter your science marks ..!"))
subs = [english,maths,science]
percentage = (english + maths + science)/3

if any(marks<0 or marks>100 for marks in subs):
    print("invalid marks.\nMarks should be from 0 to 100")
if any(marks<33 for marks in subs):
    print("You have failed ")
elif percentage >=90:
    print("Your grade is A")
elif percentage >=80:
    print("Your grade is B")
elif percentage >=50:
    print("Your grade is C")
else:
    print("Your grade is D")