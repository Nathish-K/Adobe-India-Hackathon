
# ADOBE INDIA HACKATHON - DAY 4
# Conditional Statements and Loops

print("===== FIVE PYTHON EXERCISES =====")

# Exercise 1: Positive, Negative or Zero
print("\n1. NUMBER CHECK")

num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")


# Exercise 2: Even or Odd
print("\n2. EVEN OR ODD")

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# Exercise 3: Largest of Three Numbers
print("\n3. LARGEST OF THREE")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Exercise 4: Multiplication Table
print("\n4. MULTIPLICATION TABLE")

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# Exercise 5: Sum of Natural Numbers
print("\n5. SUM OF NATURAL NUMBERS")

n = int(input("Enter a positive number: "))

if n > 0:
    total = 0

    for i in range(1, n + 1):
        total += i

    print("Sum:", total)
else:
    print("Please enter a positive number.")

