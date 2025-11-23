import math as m
#convert integer to float and vice versa
int_var = 7
float_var = 1.2

#Explicit conversion (when we force conversion)
print(float(int_var))
print(int(float_var))

#Implicit conversion (when conversion happens automatically)
result = int_var + float_var
print(result)

#Using math module 
print(m.floor(float_var))
print(m.ceil(float_var))
print(m.trunc(float_var))

#round function
print(round(float_var))

