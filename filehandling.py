# 1. Create file using 'w'
with open("sample.txt", "w") as file:
    file.write("Hello Nikhil\n")
    file.write("Python File Handling")

# 2. Read file using 'r'
with open("sample.txt", "r") as file:
    print("Reading file (r mode):")
    print(file.read())

# 3. Append using 'a'
with open("sample.txt", "a") as file:
    file.write("\nThis is appended text.")

# 4. Read again to see appended content
with open("sample.txt", "r") as file:
    print("\nAfter append (a mode):")
    print(file.read())

# 5. Create new file using 'x'
try:
    with open("newfile.txt", "x") as file:
        file.write("New file created.")
except FileExistsError:
    print("\nnewfile.txt already exists.")

# 6. Read + Write using 'r+'
with open("sample.txt", "r+") as file:
    print("\nUsing r+ mode:")
    print(file.read())
    file.write("\nAdded using r+")

# 7. Write + Read using 'w+'
with open("sample.txt", "w+") as file:
    file.write("New content using w+")
    file.seek(0)
    print("\nUsing w+ mode:")
    print(file.read())

# 8. Append + Read using 'a+'
with open("sample.txt", "a+") as file:
    file.write("\nAppending with a+")
    file.seek(0)
    print("\nUsing a+ mode:")
    print(file.read())