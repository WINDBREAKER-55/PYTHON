#Handle division by zero using try and except.
num = int(input("Enter a number to divide 100..!"))
hun = 100
try :
    div = hun/num
except ZeroDivisionError:
    print("A number can't be divided by zero \nschool me itta bhi nai sikhaya kya ..!")
else:
    print("Division =",div)
finally :
    print("Get lost")
"""
Python has many built-in exception types organized in a hierarchy, but generally, exceptions can be categorized into several broad types based on their cause or context.

### Common types of built-in Python exceptions include:

1. **ArithmeticError and its subclasses**  
   Errors related to numeric calculations:  
   - `ZeroDivisionError` (division by zero)  
   - `OverflowError` (result too large)  
   - `FloatingPointError` (floating point operation failure)

2. **IndexError and KeyError**  
   Related to container indexing or key access:  
   - `IndexError` (list index out of range)  
   - `KeyError` (dictionary key not found)

3. **TypeError**  
   Raised when an operation or function is applied to an object of inappropriate type.

4. **ValueError**  
   Raised when an operation receives an argument of the correct type but inappropriate value (e.g., converting string `"abc"` to int).

5. **NameError**  
   Raised when a local or global name is not found (undefined variable).

6. **AttributeError**  
   Raised when an attribute reference or assignment fails.

7. **IOError / OSError**  
   Errors related to input/output operations, like file not found, permission denied.

8. **ImportError**  
   Raised when an import statement fails to find the module.

9. **RuntimeError**  
   Raised when an error is detected that doesn’t fall into any other category.

10. **StopIteration**  
    Raised by iterators to signal completion.

11. **KeyboardInterrupt**  
    Raised when the user interrupts the program (Ctrl+C).

***

### How many exceptions are there exactly?

Python’s standard library defines **over 40 built-in exceptions**, many of which extend from a base `Exception` class. You can see the full hierarchy here:  
- Base class: `BaseException`  
  - Derived base class for most exceptions: `Exception`  
    - Various subclasses for specific error types above.

***

### Summary:

| Category               | Example Exceptions                         | Cause                              |
|------------------------|--------------------------------------------|----------------------------------|
| ArithmeticError        | ZeroDivisionError, OverflowError          | Numeric calculation errors        |
| LookupError            | IndexError, KeyError                       | Invalid indexing or key access    |
| TypeError              | TypeError                                 | Operation on an invalid type      |
| ValueError             | ValueError                                | Correct type, wrong value         |
| NameError              | NameError                                 | Undefined variable                |
| AttributeError         | AttributeError                            | Missing attribute access          |
| IOError/OSError        | FileNotFoundError, PermissionError        | File or OS-related errors         |
| ImportError            | ImportError                              | Module import failures            |
| RuntimeError           | RuntimeError                              | Generic runtime errors            |
| SystemExit             | SystemExit                               | Interpreter exit request          |
| KeyboardInterrupt      | KeyboardInterrupt                        | User interrupt (Ctrl+C)           |

***

Knowing these exception types helps you write precise exception handling blocks using `except` clauses tailored to the expected errors.

Would you like help on how to handle multiple exception types effectively?
"""