#unpack the tuple elements into variable 
tup = (1,2,3)
tup1 = (4,5,6,6,7,7)

a,b,c = tup
print(a,b,c)
"""
The number of variables on the left must exactly match the number of elements in the tuple,
 or else you'll get an error. To handle situations where you want to unpack some elements and 
 gather the rest, you can use the asterisk (*) operator:
"""
a ,*b , c ,d = tup1 # a , *b = tup1 || output 4 [5,6,6,7,7]
print(a,b,c,d)