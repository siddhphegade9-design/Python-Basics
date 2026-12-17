
# Python Programming Fundamentals
# AIM: To solve mathematical, logical and computational problems
# using fundamental programming constructs.

print("==============================================")
print("       PYTHON PROGRAMMING FUNDAMENTALS")
print("==============================================")

# 1. VARIABLES AND CONSTANTS
print("\n1. VARIABLES AND CONSTANTS")

name = "Student"       # Variable
age = 18               # Variable
PI = 3.14159           # Constant (by naming convention)

print("Name:", name)
print("Age:", age)
print("Value of PI:", PI)

# 2. BUILT-IN DATA TYPES
print("\n2. BUILT-IN DATA TYPES")

a = 10
b = 10.5
c = "Python"
d = True
e = [1, 2, 3]
f = (4, 5, 6)
g = {1, 2, 3}
h = {"name": "Student", "age": 18}

print(a, "is of type", type(a))
print(b, "is of type", type(b))
print(c, "is of type", type(c))
print(d, "is of type", type(d))
print(e, "is of type", type(e))
print(f, "is of type", type(f))
print(g, "is of type", type(g))
print(h, "is of type", type(h))

# 3. TYPE CONVERSION
print("\n3. TYPE CONVERSION")

num1 = "25"
num2 = int(num1)
num3 = float(num2)

print("Original value:", num1)
print("After integer conversion:", num2)
print("After float conversion:", num3)

# 4. INPUT() AND PRINT() FUNCTIONS
print("\n4. INPUT AND PRINT FUNCTIONS")

student_name = input("Enter your name: ")
print("Welcome,", student_name)

# 5. MATHEMATICAL OPERATIONS
print("\n5. MATHEMATICAL OPERATIONS")

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)

if y != 0:
    print("Division:", x / y)
    print("Floor Division:", x // y)
    print("Modulus:", x % y)
else:
    print("Division is not possible by zero.")

print("Power:", x ** y)

# 6. LOGICAL OPERATIONS
print("\n6. LOGICAL OPERATIONS")

print("Both numbers are positive:", x > 0 and y > 0)
print("At least one number is positive:", x > 0 or y > 0)
print("First number is not positive:", not (x > 0))

# 7. CONDITIONAL STATEMENTS
print("\n7. CONDITIONAL STATEMENTS")

if x > y:
    print("First number is greater.")
elif x < y:
    print("Second number is greater.")
else:
    print("Both numbers are equal.")

# 8. LOOPS
print("\n8. LOOPS")

print("Numbers from 1 to 5 using for loop:")
for i in range(1, 6):
    print(i)

print("Numbers from 1 to 5 using while loop:")
i = 1
while i <= 5:
    print(i)
    i += 1

# 9. INFINITE LOOP EXPLANATION
print("\n9. INFINITE LOOP")

print("An infinite loop runs continuously.")
print("It can be avoided by using a proper condition")
print("and updating the loop variable.")

# 10. FACTORIAL CALCULATION
print("\n10. FACTORIAL CALCULATION")

n = int(input("Enter a number to find factorial: "))

if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    print("Factorial of", n, "is:", factorial)

# 11. EVEN OR ODD
print("\n11. EVEN OR ODD")

if x % 2 == 0:
    print(x, "is an Even number.")
else:
    print(x, "is an Odd number.")

# CONCLUSION
print("\n==============================================")
print("CONCLUSION")
print("Thus, we have successfully executed Python")
print("programs to solve mathematical, logical and")
print("computational problems using appropriate")
print("programming constructs.")
print("==============================================")
