#check whether a trianle is equilateral,isosceles or scalane
#Note : equilateral trianle has all equal sides , isosceles has two and scalane has none
print("Enter the lengths of all three side of triangle, assume trianle abc")
ab=int(input("Enter the length of side ab"))
bc=int(input("Enter the length of side bc"))
ca=int(input("Enter the length of side ca"))

if ab==bc==ca :
    print("Trianle is equilateral ")
elif ab==bc or bc==ca or ca==ab :
    print("Triangle is isosceles ")
else :
    print("Triangle is scalane")
    