#LOOPS
#EXCERCISE 1
#1
total = 0
for i in range(1, 6):
    total = total + i**2
print("Sum of squares from 1 to 5 is:", total)




#2
num = 5
while num > 0:
    print(num)
    num = num - 1



#3
number = int(input("Enter a number: "))
for i in range(1, 11):
    print(number, "x", i, "=", number * i)




#4
total = 0
for i in range(0, 11):
    if i % 2 == 0:
        total = total + i
print("Sum of even numbers from 0 to 10 is:", total)



#5
n = int(input("Enter a number: "))
total = 0
for i in range(1, n + 1):
    total = total + i
print("Sum from 1 to", n, "is:", total)



#6
numbers = [10, 20, 30, 40, 50]
for num in numbers:
    print(num)



#7
for i in range(-10, 0):
    print(i)




#8
n = int(input("Enter a number: "))
for i in range(1, n + 1):
    print("Cube of", i, "is:", i**3)