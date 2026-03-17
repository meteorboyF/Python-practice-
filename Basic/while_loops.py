

name=input("Please enter you name: ")
age=int(input("Please enter your age"))

while name=="":
    name=input("Please enter you name: ")
while age<0:
    age=int(input("Please enter your age"))

print(f"your name is {name}")

print(f"your age is {age}")