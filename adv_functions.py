#1
def square_all(numbers):
    return list(map(lambda x:x**2, numbers))
nums = [2, 5, 6, 4, 12] 
result = square_all(nums)
print(result)



#2
def filter_positive(numbers):
    return list(filter(lambda x:x>0,numbers))
List_1 = [-5, 25, -2, 12, -10, 1, -3]
result = filter_positive(List_1)
print(result)



#3
from functools import reduce

def calculate_factorial(n):
    if n == 0 or n == 1:
        return 1
    return reduce(lambda x, y: x * y, range(1, n + 1))

print(calculate_factorial(5))


#4
def count_vowels(string):
    vowels = "aeiouAEIOU"
    return reduce(lambda count, char: count + 1 if char in vowels else count, string, 0)
print(count_vowels("Hello World"))