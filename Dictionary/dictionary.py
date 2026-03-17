# dictionary =  a collection of {key:value} pairs
#                        ordered and changeable. No duplicates

capitals = {"USA": "Washington D.C.",
                    "India": "New Delhi",
                    "China": "Beijing",
                    "Russia": "Moscow"}

# print(dir(capitals))
# print(help(capitals))
print(capitals.get("Japan"))
print(capitals.get("USA"))
print(f"this also shows USA {capitals["USA"]}")
if capitals.get("Russia"):
    print("That capital exists")
else:
    print("That capital doesn't exist")

capitals.update({"Germany": "Berlin"})
print(capitals)
capitals["Nepal"]="Kathmundu"
print(capitals)
capitals.pop("China")
print(capitals)
capitals.popitem()
print(capitals)
#capitals.clear()

keys = capitals.keys()
for key in capitals.keys():
   print(key)

values = capitals.values()
for value in capitals.values():
    print(value)

items = capitals.items()
for key, value in capitals.items():
   print(f"{key}: {value}")

#deleting a dictonary
alien_0 = {'color': 'green', 'points': 5}
print(alien_0)
del alien_0['points']
print(alien_0)

#Looping through all the keys
favorite_languages = {
'jen': 'python',
'sarah': 'c',
'edward': 'ruby',
'phil': 'python',
}

