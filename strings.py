# 1. Print characters at even indices
sentence = "Python is amazing"
print("Even index characters:", sentence[::2])


# 2. Replace spaces with underscores
s1 = "Python is fun and powerful"
print("Replace spaces:", s1.replace(" ", "_"))


# 3. Check if string contains only digits
s2 = "12345"

if s2.isdigit():
    print("Only digits")
else:
    print("Not only digits")


# 4. Print string in reverse order
s3 = "Python is amazing"
print("Reversed string:", s3[::-1])


# 5. Capitalize first letter of each word
s4 = "python programming is fun"
print("Capitalized:", s4.title())