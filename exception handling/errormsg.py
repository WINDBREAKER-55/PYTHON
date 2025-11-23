#Catch and print the error message of an exception.
try:
    x = 10 / 0  # This will raise ZeroDivisionError
except ZeroDivisionError as e:
    print(f"Caught an exception: {e}")
