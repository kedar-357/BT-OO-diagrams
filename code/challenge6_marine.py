# challenge6_marine.py

class Customer:
    def __init__(self, name, amount_paid):
        self.name = name
        self.amount_paid = amount_paid


class Ship:
    def __init__(self, ship_id, name):
        self.ship_id = ship_id
        self.name = name
        self.customers = []

    def add_customer(self, customer):
        self.customers.append(customer)

    def total_amount(self):
        return sum(c.amount_paid for c in self.customers)


class CruiseShip(Ship):
    def __init__(self, ship_id, name):
        super().__init__(ship_id, name)


class CargoShip(Ship):
    def __init__(self, ship_id, name):
        super().__init__(ship_id, name)


class MarineCompany:
    def __init__(self, name):
        self.name = name
        self.ships = []

    def add_ship(self, ship):
        self.ships.append(ship)

    # 1. Total amount collected by company
    def total_amount_collected(self):
        return sum(ship.total_amount() for ship in self.ships)

    # 2. Total amount for every ship
    def amount_per_ship(self):
        return {ship.name: ship.total_amount() for ship in self.ships}

    # 3. Customer details for a particular cruise ship
    def customers_of_cruise_ship(self, ship_name):
        for ship in self.ships:
            if isinstance(ship, CruiseShip) and ship.name == ship_name:
                return [(c.name, c.amount_paid) for c in ship.customers]
        return []


# ---------------- DUMMY DATA ----------------

if __name__ == "__main__":

    company = MarineCompany("Blue Ocean Marine")

    cruise1 = CruiseShip(1, "Ocean Queen")
    cruise2 = CruiseShip(2, "Sea King")

    cargo1 = CargoShip(3, "Cargo Titan")

    cruise1.add_customer(Customer("Arjun", 5000))
    cruise1.add_customer(Customer("Meena", 4500))

    cruise2.add_customer(Customer("Ravi", 6000))

    cargo1.add_customer(Customer("Logistics Corp", 12000))
    cargo1.add_customer(Customer("Trade Ltd", 8000))

    company.add_ship(cruise1)
    company.add_ship(cruise2)
    company.add_ship(cargo1)

    # ---------------- REQUIRED OUTPUTS ----------------

    print("Total amount collected by company:",
          company.total_amount_collected())

    print("\nAmount collected per ship:")
    for ship, amount in company.amount_per_ship().items():
        print(f"{ship}: {amount}")

    print("\nCustomers of cruise ship 'Ocean Queen':")
    for name, amount in company.customers_of_cruise_ship("Ocean Queen"):
        print(f"{name} paid {amount}")
