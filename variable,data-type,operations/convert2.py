#converting degree to fahrenheit and vice versa 
#formula 0 degree(9/5) + 32 = 32 fahrenheit 
degree = int(input("Enter current temperature in degrees ..!"))
fahrenheit = round(degree*(9/5)+32)
print(f"{degree} degrees == {fahrenheit} fahrenheit")
