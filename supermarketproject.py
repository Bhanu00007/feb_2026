customer = input("Enter Customer Name: ")

# Product Menu
menu = '''
Wheat      Rs 12/kg
Tea        Rs 15/pack
Milk       Rs 25/liter
Butter     Rs 50/kg
Cheese     Rs 60/kg
Biscuits   Rs 10/pack
Horlicks   Rs 180/bottle
'''

# Initialization
cart = []
grand_total = 0
item_names = []
quantities = []
costs = []

# Prices dictionary
products = {
    'wheat': 12,
    'tea': 15,
    'milk': 25,
    'butter': 50,
    'cheese': 60,
    'biscuits': 10,
    'horlicks': 180
}

while True:
    choice = input("Enter 1 to view menu or 2 to quit: ")
    
    if choice == '2':
        print("Thank you! Visit again 😊")
        break

    elif choice == '1':
        print(menu)

        while True:
            buy = input("Press 1 to purchase or 2 to stop: ")

            if buy == '2':
                print("Billing process started...")
                break

            elif buy == '1':
                selected_item = input("Enter product name: ").lower()

                while True:
                    qty_input = input("Enter quantity: ")
                    if qty_input.isdigit():
                        qty = int(qty_input)
                        break
                    else:
                        print("Invalid input! Enter numbers only.")

                if selected_item in products:
                    cost = qty * products[selected_item]
                    cart.append((selected_item, qty, products[selected_item], cost))
                    grand_total += cost

                    item_names.append(selected_item)
                    quantities.append(qty)
                    costs.append(cost)
                else:
                    print("Item not found in store!")

        # Bill generation
        if grand_total > 0:
            gst = (grand_total * 10) / 100
            net_amount = grand_total + gst

            print("\n", 25 * "=", "FreshMart Grocery Store", 25 * "=")
            print(30 * " ", "Vijayawada")
            print("Customer:", customer)
            print(75 * "-")
            print("No.", 10 * " ", "Product", 8 * " ", "Qty", 8 * " ", "Amount")

            for i in range(len(cart)):
                print(i + 1, 12 * " ", item_names[i], 8 * " ", quantities[i], 8 * " ", costs[i])

            print(75 * "-")
            print(50 * " ", "Total:", "Rs", grand_total)
            print(50 * " ", "GST (10%):", "Rs", gst)
            print(75 * "-")
            print(50 * " ", "Payable Amount:", "Rs", net_amount)
            print(75 * "-")
            print(25 * " ", "Thank You! Come Again 🙏")
            print(75 * "-")