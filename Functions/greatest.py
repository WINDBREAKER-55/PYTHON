#A funcion which finds greatest from 3 numbers
def great(n1,n2,n3):
    max = n1
    if n2 > n1 :
        max = n2
    if n3 > max:
        max = n3
    return max
print("The greatest of three numbers is",great(9,6,4))
