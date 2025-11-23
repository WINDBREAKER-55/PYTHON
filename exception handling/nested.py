#Demonstrate nested try-except.
def nested_try_example():
    try:
        num1 = int(input("Enter numerator: "))
        try:
            num2 = int(input("Enter denominator: "))
            result = num1 / num2
        except ZeroDivisionError:
            print("Inner exception: Cannot divide by zero.")
        else:
            print(f"Division result is {result}")
    except ValueError:
        print("Outer exception: Invalid input! Please enter integers.")
    finally:
        print("Operation finished.")

# Run the example
nested_try_example()
