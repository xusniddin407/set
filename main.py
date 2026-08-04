tuple = (True , "salom", "sozlae", 12.4 , 17 , 45, ["mevalar"], False)
print(tuple.index(False)) 

set = {True , 12 , "qosh", 8.3, 78 , "meva",False }
add = (input("add Element: "))

print(set.add(add))
print(set) 

set2 = {True, False, 67 , 85 , "tuple"}
print(set.intersection(set2)) 

print(set.difference(set2))  

print(set.union(set2))
print(set)  