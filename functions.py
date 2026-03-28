#1
def add(a,b):
    return (a+b)
result=add(10,25)
print(result)

#2
def square(x):
    return (x**2)
result=square(7)
print(result)

#3
def factorial(n):
    if n<0:
        print("only positive integer")
    elif n==0 or n==1:
        return 1
    else:
        result=1
        for i in range(2,n+1):
            result*=i
        return result
    
final_answer=factorial(4)
print(final_answer)

#4
def maximum(*a):
    return max(*a)
print(maximum(12,45,67,23,89,34,90,11))

#5
def reverse(s):
    return s[::-1]
result=reverse("coding world")
print(result)

#6
def is_prime(n):
    if n<0:
        return "enter only positive integer"
    for i in range(2,n):
        if n%i==0:
            return False
        else:
            return True
print(is_prime(9))

#7
def fibonacci(n):
    if n<=0:
        return "take positive integer"
    elif n==1:
        return 0
    elif n==2:
        return 1
    else:
        a,b=0,1
        for i in range(3,n+1):
            c=a+b
            a,b=b,c
        return b
print(fibonacci(8)) 

#8
def is_palindrome(s):
    if s==s[::-1]:
        return True
    else:
        return False
    
print(is_palindrome("level"))
print(is_palindrome("python"))
print(is_palindrome("radar"))

#9
def sum_of_squares(*a):
    sum=0
    for i in a:
        squares=i**2
        sum+=squares
    return sum
print(sum_of_squares(2,4,6))

#10
def average(*numbers):
    sum=0
    for i in numbers:
        sum+=i
    average_value=sum/len(numbers)
    return average_value
print(average(15,25,35,45))