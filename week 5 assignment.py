# Base class
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery  # percentage

    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"{self.model} charged to {self.battery}%")

    def use(self, hours):
        drain = hours * 10
        self.battery = max(0, self.battery - drain)
        print(f"{self.model} used for {hours} hrs. Battery: {self.battery}%")

# Subclass with inheritance
class iPhone(Smartphone):
    def __init__(self, model, battery, ios_version):
        super().__init__("Apple", model, battery)  # calling parent constructor
        self.ios_version = ios_version

    def update_ios(self, new_version):
        print(f"Updating {self.model} from iOS {self.ios_version} to iOS {new_version}...")
        self.ios_version = new_version
        print("Update complete ✅")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S23", 80)
phone1.use(3)
phone1.charge(15)

iphone = iPhone("iPhone 15 Pro", 60, "iOS 17")
iphone.use(2)
iphone.update_ios("iOS 18")
