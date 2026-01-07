print("  Welcome to Personal Data Collector  ")
print("\n")

name = input("Enter your full name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in cm: "))
favourite_number= float(input("Enter your favourite number: "))

birth_year = 2026 - age

print("Name:", name)
print("Age:", age)
print("Height:", height, "cm")
print("favourite number:", favourite_number)
print("Estimated Birth Year:", birth_year)

print("Type of name:", type(name))
print("Type of age:", type(age))
print("Type of height:", type(height))
print("Type of favourite_number:", type(favourite_number))

print("Memory address of name:", id(name))
print("Memory address of age:", id(age))
print("Memory address of height:", id(height))
print("Memory address of favourite number:", id(favourite_number))


print("\nThank you for using the Personal Data Collector! 😊")
