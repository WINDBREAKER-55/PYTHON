#Raise a custom exception for negative numbers.
class negative(Exception):
    def __init__(self,message):
        super().__init__(message)
        self.message = message 
def check_negative(num):
    if num < 0 :
        raise negative("Number entered can't be negative here..!")
    else :
        print("num = ",num)
try :
    num = int(input("Enter a number..!"))
    check_negative(num)
except ValueError:
    print("Enter appropriate value bozo..!")
except negative as e:
    print("custom error :",e.message)
else :
    print("No exception congratulations ..!")
finally:
    print("Now get lost from here")