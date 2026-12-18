class MenuItem:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def display_item(self):
        print(f"{self.name} - KSh {self.price} ({self.category})")

    def change_price(self, new_price):
        if new_price > 0:
            self.price = new_price
            return True
        return False

    def update_name(self, new_name):
        if new_name.strip() != "":
            self.name = new_name.strip()
            return True
        return False

    def get_price(self):
        return self.price


class Menu:
    def __init__(self):
        self.items = [
            MenuItem("Chicken", 650, "Main Course"),
            MenuItem("Chips", 200, "Side Dish"),
            MenuItem("Beef Burger", 450, "Main Course"),
            MenuItem("Soda", 100, "Drinks"),
            MenuItem("Tea", 80, "Drinks")
        ]

    def add_item(self, item):
        self.items.append(item)
        print(f"Added {item.name} to the menu.")

    def remove_item(self, name):
        for item in self.items:
            if item.name.lower() == name.lower():
                self.items.remove(item)
                print(f"Removed {item.name} from the menu.")
                return True
        print("Item not found on the menu.")
        return False

    def find_item(self, name):
        for item in self.items:
            if item.name.lower() == name.lower():
                return item
        return None

    def show_menu(self):
        print("\n--- RESTAURANT MENU ---")
        for item in self.items:
            item.display_item()
        print("-----------------------")


class Order:
    def __init__(self, order_number, customer_name):
        self.order_number = order_number
        self.customer_name = customer_name
        self.items = []
        self.status = "Pending"

    def add_food(self, menu_item, quantity):
        if menu_item is None:
            print("That item is not on the menu.")
            return False

        if quantity <= 0:
            print("Quantity must be at least 1.")
            return False

        for item in self.items:
            if item["name"].lower() == menu_item.name.lower():
                item["quantity"] += quantity
                print(f"Updated {menu_item.name} quantity to {item['quantity']}.")
                return True

        self.items.append({
            "name": menu_item.name,
            "price": menu_item.price,
            "quantity": quantity
        })
        print(f"Added {quantity}x {menu_item.name} to order.")
        return True

    def remove_food(self, name):
        for item in self.items:
            if item["name"].lower() == name.lower():
                self.items.remove(item)
                print(f"Removed {item['name']} from order.")
                return True
        print("That food is not in this order.")
        return False

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item["price"] * item["quantity"]
        return total

    def show_order(self):
        print(f"\nOrder #{self.order_number} | Customer: {self.customer_name}")
        if not self.items:
            print("No items ordered yet.")
        else:
            for item in self.items:
                subtotal = item["price"] * item["quantity"]
                print(f"- {item['name']} x{item['quantity']} = KSh {subtotal}")
        print(f"Total: KSh {self.calculate_total()}")
        print(f"Status: {self.status}")

    def update_status(self, new_status):
        self.status = new_status