#function that excepts variable length arguments 
def sum(*args):
    sum=0
    for num in args:
        sum +=num
    return sum
print("Sum = ",sum(1,0,3))