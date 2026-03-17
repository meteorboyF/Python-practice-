
#   List  = [] ordered and changeable. Duplicates OK
#   Set   = {} unordered and immutable, but Add/Remove OK. NO duplicates
#   Tuple = () ordered and unchangeable. Duplicates OK. FASTER

fruits=["Apple","Banana","Orange","Pineapple"]

print(fruits)

for fruit in fruits:
    print(fruit)

#print(dir(fruits))

#print(help(fruits))

fruits.append("Tomato")
print(fruits)
fruits.remove("Tomato")
print(fruits)
fruits.insert(0,"Cucumber")
print(fruits)
fruits.sort()
print(fruits)
fruits.reverse()
print(fruits)
print(fruits.count("Banana"))
print(fruits.index("Cucumber"))
print(len(fruits))
print("Orange" in fruits)
fruits.pop()
print(fruits)
fruits.pop()
print(fruits)