# ----------- DIGITAL BANK SYSTEM -------------

class UserAccount:
    def __init__(self, user_id, pin, amount=0):
        self.user_id = user_id
        self.pin = pin
        self.amount = amount

    def add_money(self, cash):
        self.amount += cash
        print(f"\nDeposited: {cash}\nAvailable Balance: {self.amount}")

    def take_money(self, cash):
        if self.amount >= cash:
            self.amount -= cash
            print(f"\nWithdrawn: {cash}\nRemaining Balance: {self.amount}")
        else:
            print("Not enough balance")

    def check_amount(self):
        return self.amount

    def show_details(self):
        print("\n--- Account Summary ---")
        print(f"User ID: {self.user_id}")
        print(f"Balance: {self.amount}")


class BankService:
    def __init__(self):
        self.users = {}

    def register_user(self, user_id, pin):
        if user_id in self.users:
            print("User already exists!")
        else:
            self.users[user_id] = UserAccount(user_id, pin)
            print("\nAccount Created Successfully")
            print("------ Welcome to Digital Bank ------")

    def authenticate(self, user_id, pin):
        if user_id in self.users:
            acc = self.users[user_id]
            if acc.pin == pin:
                print("Login Successful ✅")
                return acc
            else:
                print("Wrong PIN ❌")
        else:
            print("User not found ❌")
        return None


# Main Program
bank_app = BankService()

while True:
    print("\n====== MAIN MENU ======")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    option = input("Choose option (1-3): ")

    if option == '1':
        uid = input("Create User ID: ")
        pin = input("Create PIN: ")
        bank_app.register_user(uid, pin)

    elif option == '2':
        uid = input("Enter User ID: ")
        pin = input("Enter PIN: ")
        user = bank_app.authenticate(uid, pin)

        if user:
            while True:
                print("\n---- USER DASHBOARD ----")
                print("1. Add Money")
                print("2. Withdraw Money")
                print("3. View Balance")
                print("4. Account Info")
                print("5. Logout")

                opt = input("Select option (1-5): ")

                if opt == '1':
                    amt = int(input("Enter amount to deposit: "))
                    user.add_money(amt)

                elif opt == '2':
                    amt = int(input("Enter amount to withdraw: "))
                    user.take_money(amt)

                elif opt == '3':
                    print(f"Balance: {user.check_amount()}")

                elif opt == '4':
                    user.show_details()

                elif opt == '5':
                    print("\nLogged out successfully 🙏")
                    break

                else:
                    print("Invalid option!")

    elif option == '3':
        print("\nThank you for using Digital Bank 💙")
        break

    else:
        print("Invalid choice!")