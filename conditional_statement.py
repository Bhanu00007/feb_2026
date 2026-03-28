
# conditional_statements.py
# 1. 
ch= input("Enter a character: ")
if ch.upper() in "AEIOU":
    print(f"{ch} is a Vowel")
else:
    print(f"{ch} is Not a Vowel")


# 2.
age = int(input("Enter age: "))
if age <= 12:
    print(f"Age group: Child")
elif age <= 17:
    print(f"Age group: Teenager")
elif age <= 64:
    print(f"Age group: Adult")
else:
    print(f"Age group: Senior")


# 3.
num = int(input("Enter a number: "))
if num > 0:
    print(f"The number is Positive")
elif num < 0:
    print(f"The number is Negative")
else:
    print(f"The number is Zero")


# 4.
year = int(input("Enter year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a Leap Year")
else:
    print(f"{year} is Not a Leap Year")


# 5. 
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print(f"Result: {a + b}")
elif op == "-":
    print(f"Result: {a - b}")
elif op == "*":
    print(f"Result: {a * b}")
elif op == "/":
    print(f"Result: {a / b}")
else:
    print("Invalid operator")


# 6.
num= int(input("Enter a number to check even or odd: "))
result = "Even" if num % 2 == 0 else "Odd"
print(f"The number {num} is {result}")


# 7.
price = float(input("Enter original price: "))
discount = float(input("Enter discount percentage: "))
final_price = price - (price * discount / 100)
print(f"Final price after discount is {final_price}")


# 8.
wt = float(input("Enter weight in kg: "))
ht = float(input("Enter height in meters: "))
bmi = wt / (ht ** 2)
print(f"Your BMI is {bmi}")
