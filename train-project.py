# ----------- TRAIN RESERVATION SYSTEM ------------

import random


class Rail:
    def __init__(self, number, start, end, seats):
        self.number = number
        self.start = start
        self.end = end
        self.seats = seats

    def show_train(self):
        print(f"Train No: {self.number}")
        print(f"From: {self.start}")
        print(f"To: {self.end}")
        print(f"Seats Available: {self.seats}\n")

    def reserve(self, count):
        if count > self.seats:
            return None
        else:
            tickets = []
            for _ in range(count):
                tickets.append(random.randint(100000, 999999))
            self.seats -= count
            return tickets


class Traveler:
    def __init__(self, name, age, gender, mobile):
        self.name = name
        self.age = age
        self.gender = gender
        self.mobile = mobile

    def show_traveler(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
        print(f"Mobile: {self.mobile}")


class Booking:
    def __init__(self, train, start, end, people, ticket_no):
        self.train = train
        self.start = start
        self.end = end
        self.people = people
        self.ticket_no = ticket_no

    def show_ticket(self):
        print(f"\nTrain No: {self.train.number}")
        print(f"From: {self.start}")
        print(f"To: {self.end}")
        print(f"PNR: {self.ticket_no}")
        for p in self.people:
            p.show_traveler()
        print()


class User:
    def __init__(self, user, pwd):
        self.user = user
        self.pwd = pwd

    def verify(self, pwd):
        return self.pwd == pwd


# Predefined users
users = [
    User("admin", "1234"),
    User("guest", "0000")
]

current_user = None

# Login / Register
while True:
    print("\n1. Register\n2. Login")
    ch = input("Enter choice: ")

    if ch == "1":
        u = input("New Username: ")
        p = input("New Password: ")
        users.append(User(u, p))
        print("Account created successfully!")

    elif ch == "2":
        u = input("Username: ")
        p = input("Password: ")

        for usr in users:
            if usr.user == u and usr.verify(p):
                current_user = usr
                break

        if current_user:
            print(f"\nWelcome {current_user.user}")
            break
        else:
            print("Invalid login!")

    else:
        print("Wrong choice!")


# Train List
if current_user:
    trains = [
        Rail("101", "Hyderabad", "Chennai", 30),
        Rail("102", "Hyderabad", "Delhi", 20),
        Rail("103", "Vijayawada", "Mumbai", 2),
    ]

    print("\n--- Available Trains ---\n")
    for t in trains:
        t.show_train()

    # Booking Input
    while True:
        try:
            t_no = input("Enter Train No: ")
            count = int(input("Number of Tickets: "))

            if count <= 0:
                raise ValueError("Tickets must be > 0")

            selected = None
            for t in trains:
                if t.number == t_no:
                    selected = t
                    if count > t.seats:
                        raise ValueError("Not enough seats")
                    break

            if not selected:
                raise ValueError("Invalid Train Number")

            break

        except ValueError as e:
            print("Error:", e)

    # Passenger Details
    persons = []
    for i in range(count):
        print(f"\nEnter Passenger {i+1} details:")
        while True:
            try:
                name = input("Name: ")
                age = int(input("Age: "))
                gender = input("Gender: ")
                mobile = input("Mobile: ")

                if not name:
                    raise ValueError("Name empty")
                if age <= 0 or age > 120:
                    raise ValueError("Invalid age")
                if len(mobile) != 10 or not mobile.isdigit():
                    raise ValueError("Invalid mobile")

                persons.append(Traveler(name, age, gender, mobile))
                break

            except ValueError as e:
                print("Error:", e)

    # Booking Process
    pnr_numbers = selected.reserve(count)

    if pnr_numbers is None:
        print("Booking Failed!")
    else:
        print("\n------ Booking Confirmed ------")

        for i in range(count):
            tk = Booking(selected, selected.start, selected.end,
                    [persons[i]], pnr_numbers[i])
            tk.show_ticket()

        print("\nThank you! Have a safe journey 🚆")