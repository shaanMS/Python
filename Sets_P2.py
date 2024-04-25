# set intersection using & operator 


a  = {4,5,6,7,8,9,99}.intersection({7,8,9,44,5,6})
b = a
print("set A using \'Intersection Method \"",a,"    ",type(a))


a  = {4,5,6,7,8,977,99}.intersection({7,8,9,44,5,6})

print(a == b)

print("Using & Operator ",a&b)

print("--------------Union of sets ")

a = {4,5,6,7,8,9}.union({5.9})

b = {1,2,3,4,5,6,7,8,9}

print("Union Of  Sets ",a)

print(a|b)

print("Difference of sets ")

print(a-b)

print("Diffrence using - ", a.difference(b))

print("Symmetric Difference ")

a = {7,8,9,4,5,6}

print("Set a  =  ",a)

b = {77,8,8,9,4,5,66}

print("Set b= ",b)

print("Symmetric Difference using Exor operator  ",a^b)


print("Symmeric Difference using method",a.symmetric_difference(b))

a  = {"shaan","sid","hello"}

b = {"shaan"}


print(a>=b)


print("◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘◘")


s = str(5)+"hello"

print(s)