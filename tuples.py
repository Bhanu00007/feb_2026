# 1. Create a Tuple
my_tuple = ("Bhanu", 21, "Blue")
print(my_tuple)


# 2. Access Tuple Elements
days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
print(days[2])   # Third element


# 3. Tuple Concatenation
odd_numbers = (1, 3, 5)
even_numbers = (2, 4, 6)
result = odd_numbers + even_numbers
print(result)


# 4. Tuple Unpacking
rectangle = (10, 5)   # length, width
length, width = rectangle
area = length * width
print("Area of rectangle:", area)


# 5. Check if an Element Exists
numbers = (1, 2, 3, 4, 5)
print(3 in numbers)


# 6. Supermarket Bill Program
products = [("Apple", 99), ("Banana", 99), ("Milk", 49)]

print("Purchased Products :", products)
print("\n")

print("Product \t Price")
print("-" * 25)

grand_total = 0

for name, cost in products:
    print(f"{name} \t\t {float(cost):.2f}")
    grand_total += cost

print("-" * 25)
print(f"Grand Total \t {float(grand_total):.2f}")
print("\n")