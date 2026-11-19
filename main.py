print("Welcome to the Interactive Personal Data Collector")
print()

name = input("please enter your name:- ")
age = int(input("please enter your Age:-"))
height = float(input("please enter your height in meters:-"))
favourite_number = int(input("please enter your fav number:-"))
print()
print("Thanks you we collected your information")

print()


print(f"name: {name} (type: {type(name)}, memory address:{id(name)})")
print(f"age: {age} (type: {type(age)}, memory address:{id(age)})")
print(f"name: {height}(type: {type(height)},memory address:{id(height)})")
print(f"name: {favourite_number} (type: {type(favourite_number)}, memory address:{id(favourite_number)})")

current_age = 2026 - age
print()
print(f"your age is approx: {current_age} (based on your age of {age})")
print()
print("Thank you fpr using personl data")
