# ================================
# Python Loop Practice Collection
# ================================

# While loop example
x = 1
while x <= 10:
    print("Number:", x)
    x += 1

# For loop example
for i in range(1, 11):
    print(i)

# While loop with condition
x = 1
while x <= 20:
    if x % 2 == 0:
        print(x, "is even")
    x += 1

# For loop with condition
for i in range(1, 21):
    if i % 2 == 0:
        print(i, "is even")

# Multiplication Table (fixed number)
num = 5
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# Sum using loop
total = 0
for i in range(1, 11):
    total += 1
    print("Sum is", total)

# Loop through a list
fruits = ["banana", "apple", "orange", "mango"]
for fruit in fruits:
    print("I like", fruit)

# While loop with list
fruits = ["banana", "apple", "orange", "mango"]
i = 0
while i < len(fruits):
    print("Fruit:", fruits[i])
    i += 1

# Repeated prints with for and while
for i in range(5):
    print("I am learning Python")

x = 1
while x <= 5:
    print("Step:", x)
    x += 1

for i in range(5):
    print("Aman Pandey")

x = 1
while x <= 5:
    print("Aman Pandey")
    x += 1

# Multiplication Tables with for and while
num = 2
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

num = 2
i = 1
while i <= 10:
    print(f"{num} x {i} = {num * i}")
    i += 1

num = 3
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# Multiplication table with user input
num = int(input("Enter a number for its multiplication table: "))
print(f"\n--- Multiplication Table of {num} ---")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# Multiplication table with custom range
num = int(input("Enter a number for its multiplication table: "))
end = int(input(f"Enter the range up to which you want the table of {num}: "))
print(f"\n--- Multiplication Table of {num} ---")
for i in range(1, end + 1):
    print(f"{num} x {i} = {num * i}")

# Multiplication table using while loop
num = int(input("Enter a number for its multiplication table: "))
end = int(input(f"Enter the range up to which you want the table of {num}: "))
print(f"\n --- Multiplication Table of {num} ---")
i = 1
while i <= end:
    print(f"{num} x {i} = {num * i}")
    i += 1

# Multiple tables from start to end
start = int(input("Enter the starting number: "))
end = int(input("Enter the ending number: "))
limit = int(input("Enter the range (till where each table should go): "))

print(f"\n --- Multiplication Tables from {start} to {end} ---\n")
for num in range(start, end + 1):
    print(f"Table of {num}:")
    for i in range(1, limit + 1):
        print(f"{num} x {i} = {num * i}")
    print("-" * 20)

# Student grading system
students = int(input("Enter number of students: "))
for i in range(students):
    name = input("\nEnter student's name: ")
    marks = int(input(f"Enter marks of {name}: "))
    if marks >= 90:
        grade = "A+"
    elif marks >= 75:
        grade = "A"
    elif marks >= 50:
        grade = "B"
    else:
        grade = "Fail"
    print(f"Student: {name} | Marks: {marks} | Grade: {grade}")

# Even and odd number check
start = int(input("Enter start number: "))
end = int(input("Enter end number: "))

print("\n --- Even and Odd Numbers ---")
for i in range(start, end + 1):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")

# List printing
fruits = ["apple", "banana", "orange"]
for f in fruits:
    print("I like", f)

fruits = ["apple", "banana", "orange"]
print(fruits)
print(fruits[0])
print(fruits[1])

# Marks checking
marks = [90, 75, 40, 56]
for m in marks:
    if m >= 50:
        print(f"{m} pass")
    else:
        print(f"{m} fail")

# Even and odd numbers again
start = int(input("Enter start number: "))
end = int(input("Enter end number: "))

print("\n--- Even and Odd Numbers ---")
for i in range(start, end + 1):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")
