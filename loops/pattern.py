# print this pattern 
"""
*
**
***
****
*****
"""
n = int(input("Enter a number and see magic ..!"))
for i in range(n):
    for j in range(i):
        print( "* ",end='')
    print()
