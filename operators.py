#TASK1
#CODING EXERCISE 
#1 Create a program that takes user input for their name and age. Use formatted strings (f-strings) to print a message welcoming the user and stating their age. in python use comments for better explanning
name = input("Enter your name: ")
age = input("Enter your age: ")
print(f"Welcome {name} You are {age} years old")


#2Create a list called numbers that contains integers from 1 to 10.
numbers =[1,2,3,4,5,6,7,8,9,10]
print(5 in numbers)
print(15 not in numbers)


#TASK 2
#C0DING EXERCISE
#1 
length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))
area = length * width
print(f"The area of the rectangle is {area}")


#2
item_price = int(input("Enter the item price: "))
price_increase = item_price + 200
item_price -= 75
print(price_increase)
print(item_price)


#3
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"Temperature in Fahrenheit is {fahrenheit}")


#4
amount = 75000
years = 3
rate = 8
simple_interest = (amount * years * rate) / 100
final_amount = amount + simple_interest
print(f"Final amount is {final_amount}")


#5
name1 = input("Enter first string: ")
name2 = input("Enter second string: ")
result = name1 + name2
print("Concatenated string is:", result)


#6
km = float(input("Enter kilometers: "))
miles = km * 0.62
print("Miles =", miles)
