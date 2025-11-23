year = int(input("Enter a year "))
"""The reason why not every year divisible by 4 is a leap year, despite the rule "every 4 years 
is a leap year," is because the Earth doesn't orbit the Sun in exactly 365.25 days (which would 
make a simple 4-year leap rule perfect). The actual solar year is about 365.2422 days, which is 
slightly shorter.
Adding a leap day every 4 years adds a bit too much time, causing the calendar to drift by about
3 days every 400 years. To correct this, the Gregorian calendar adds the following exceptions:
Every year divisible by 4 is a leap year unless it is divisible by 100.
If the year is divisible by 100, it is not a leap year unless it is also divisible by 400.
Thus:
Year 200 is divisible by 4 and by 100, but not by 400 → not a leap year.
Year 2000 is divisible by 400 → it is a leap year.
This adjustment ensures the calendar stays aligned with the Earth's orbit and the seasons over 
long periods.
So although 200 is divisible by 4, because it's a century year not divisible by 400, it is 
excluded from being a leap year.
This is why counting every 4 years without exceptions doesn't work perfectly for leap years.​"""
while(True):
    if (year%4 == 0 and year%100 != 0) or year%400 == 0 :
        print("It's a leap year ..!")
        year = int(input("Enter a year "))
    elif year == 5:
        break
    else :
        print("It's not a leap year ..!")
        year = int(input("Enter a year "))

