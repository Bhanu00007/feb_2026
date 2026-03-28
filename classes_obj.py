class LaptopDevice:

    def __init__(self, company, version, cost, memory):
        self.company = company
        self.version = version
        self.cost = cost
        self.memory = memory

    def show_info(self):
        print("Laptop Information")
        print("Company :", self.company)
        print("Version :", self.version)
        print("Cost    :", self.cost)
        print("Memory  :", self.memory)


lap = LaptopDevice("Dell", "Vostro 14", 55000, "8GB")
lap.show_info()