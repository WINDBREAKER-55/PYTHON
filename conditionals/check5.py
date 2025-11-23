#check whether the given year is current year or not.
from datetime import date

#get current year from systems date
current_year = date.today().year

#input
year = int(input("Enter the current year ..!"))

#checking whether our user could accomplish a simple given task or not 
if current_year == year :
    print("Good job")
else:
    print("You suck man , can't you even enter our current year ..!")
    print("FYI our current year is ",current_year)