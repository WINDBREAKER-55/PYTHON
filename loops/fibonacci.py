#print a fibonacci sequence upto n th term
num = int(input("Enter a number and i will get you fibonacci sequence of that much number "))
zero=0
one=1
print(zero)
print(one)
for i in range(num-2):
    temp = zero + one 
    print(temp)
    zero = one 
    one = temp
    
"""n = int(input("Enter the number of terms: "))

a, b = 0, 1
count = 0

if n <= 0:
    print("Please enter a positive integer.")
elif n == 1:
    print("Fibonacci sequence up to 1 term:")
    print(a)
else:
    print(f"Fibonacci sequence up to {n} terms:")
    while count < n:
        print(a, end=' ')
        a, b = b, a + b
        count += 1
"""