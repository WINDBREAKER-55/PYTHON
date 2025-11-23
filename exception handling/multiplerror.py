#Create a function that catches multiple exceptions.
def divide_numbers():
    try :
        num1 = int(input("Enter a number "))
        num2 = int(input("Enter number again for diving the number above"))
        div = num1/num2
    except ZeroDivisionError:
        print("a number can't be divided by zero ")
    except ValueError:
        print("enter appropriate value bozo")
    except (TypeError,OverflowError) as e:
        print(f"other error occired {e}")
    else:
        print("division",div)

divide_numbers()