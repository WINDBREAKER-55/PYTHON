#create a function with default arguments 
#See there are three types of argument in python 
"""
Certainly! Here's a summary of the three types of function arguments in Python:

- **Positional Arguments:** Values are passed to functions in the exact order of parameters. The position determines which value goes to which parameter.

- **Keyword Arguments:** Values are passed by explicitly naming the parameters. Order doesn't matter, improving clarity and flexibility.

- **Default Arguments:** Parameters have default values, which are used if no value is provided during the call. They allow functions to be called with fewer arguments.

These argument types help make Python functions more flexible, readable, and easier to use.
"""

def num(a,b=10):
    return a+b 
print(" sum ",num(10))