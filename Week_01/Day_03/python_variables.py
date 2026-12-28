
# ADOBE INDIA HACKATHON - DAY 3
# Variables, Data Types and Input/Output

print("===== STUDENT INFORMATION SYSTEM =====")

# 1. Variables and Data Types
name = input("Enter your name: ")
age = int(input("Enter your age: "))
department = input("Enter your department: ")
cgpa = float(input("Enter your CGPA: "))
is_student = True

# 2. Display Information
print("\n===== STUDENT DETAILS =====")
print("Name:", name)
print("Age:", age)
print("Department:", department)
print("CGPA:", f"{cgpa:.2f}")
print("Student Status:", is_student)

# 3. Display Data Types
print("\n===== DATA TYPES =====")
print("Name:", type(name))
print("Age:", type(age))
print("Department:", type(department))
print("CGPA:", type(cgpa))
print("Student Status:", type(is_student))

# 4. Arithmetic Operations
print("\n===== ARITHMETIC OPERATIONS =====")

a = 20
b = 10

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

# 5. Type Conversion
print("\n===== TYPE CONVERSION =====")

number = "100"
converted_number = int(number)

print("Original value:", number)
print("Original type:", type(number))
print("Converted value:", converted_number)
print("Converted type:", type(converted_number))
