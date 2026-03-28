class Account:

    def __init__(self, holder_name, acc_id, amount):
        self.holder_name = holder_name
        self.acc_id = acc_id
        self.amount = amount

    def add_money(self, cash):
        self.amount += cash
        print("Money Added Successfully!")

    def take_money(self, cash):
        if cash > self.amount:
            print("Not Enough Balance")
        else:
            self.amount -= cash
            print("Money Withdrawn Successfully!")

    def show_balance(self):
        print("Available Balance:", self.amount)


class ATMSystem(Account):

    def options(self):
        while True:
            print("\n----- ATM OPTIONS -----")
            print("1. Add Money")
            print("2. Withdraw Money")
            print("3. View Balance")
            print("4. Quit")

            option = input("Select option: ")

            if option == '1':
                cash = float(input("Enter amount to add: "))
                self.add_money(cash)

            elif option == '2':
                cash = float(input("Enter amount to withdraw: "))
                self.take_money(cash)

            elif option == '3':
                self.show_balance()

            elif option == '4':
                print("Thank you! Visit Again")
                break

            else:
                print("Wrong Option! Please try again.")


# User Input
username = input("Enter Account Holder Name: ")
account_id = int(input("Enter Account Number: "))
initial_amount = float(input("Enter Starting Balance: "))

customer = ATMSystem(username, account_id, initial_amount)
customer.options()