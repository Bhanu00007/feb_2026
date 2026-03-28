#EXCERCISE
# Problem 1: Using break in a While Loop

numbers = [25, 30, 20, 40, 15, 25]
total = 0
i = 0

while i < len(numbers):
    total += numbers[i]
    if total > 100:
        print("Sum exceeded 100")
        break
    i += 1

print("Sum:", total)


# Problem 2: Using continue in a For Loop

for i in range(1, 601):
    if i % 2 == 0:
        continue
    print(i)


# Problem 3: Using pass in Conditional Statements

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    pass


# Problem 4: Combining Transfer Statements

words = ["hello", "skip", "world", "break", "python"]

for word in words:
    if word == "break":
        break
    if word == "skip":
        continue
    print(word)
