import json
import os


DATA_FILE = "canteen_orders.json"


class MenuItem:
    def __init__(self, item_id, name, price, stock):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.stock = stock

    def show_details(self):
        print(
            f"{self.item_id}. {self.name} | "
            f"Price: Rs. {self.price:.2f} | Stock: {self.stock}"
        )


class FoodOrder:
    def __init__(self, token, customer_name, items, total, status="Pending"):
        self.token = token
        self.customer_name = customer_name
        self.items = items
        self.total = total
        self.status = status

    def show_details(self):
        print("\nToken:", self.token)
        print("Customer:", self.customer_name)
        for item in self.items:
            print(f"- {item['name']} x {item['quantity']} = Rs. {item['subtotal']:.2f}")
        print(f"Total: Rs. {self.total:.2f}")
        print("Status:", self.status)


class CanteenManager:
    def __init__(self):
        self.menu = []
        self.orders = []
        self.next_token = 1
        self.load_data()

    def add_menu_item(self):
        name = input("Food item name: ").strip()
        if not name:
            print("Item name cannot be empty.")
            return

        try:
            price = float(input("Price: Rs. "))
            stock = int(input("Available quantity: "))
            if price <= 0 or stock < 0:
                print("Enter a price above zero and stock zero or more.")
                return
        except ValueError:
            print("Enter a valid price and whole number for stock.")
            return

        item_id = len(self.menu) + 1
        item = MenuItem(item_id, name, price, stock)
        self.menu.append(item)
        self.save_data()
        print("Food item added to the menu.")

    def show_menu(self):
        if not self.menu:
            print("Menu is empty. Add food items first.")
            return

        print("\n------ CANTEEN MENU ------")
        for item in self.menu:
            item.show_details()

    def place_order(self):
        if not self.menu:
            print("No food items are available.")
            return

        customer = input("Customer name: ").strip()
        if not customer:
            print("Customer name cannot be empty.")
            return

        self.show_menu()
        order_items = []
        total = 0

        while True:
            choice = input("\nEnter item ID (or 0 to finish): ").strip()
            if choice == "0":
                break

            try:
                item_id = int(choice)
                quantity = int(input("Quantity: "))
                if quantity <= 0:
                    print("Quantity must be at least 1.")
                    continue
            except ValueError:
                print("Enter a valid item ID and quantity.")
                continue

            item = next((food for food in self.menu if food.item_id == item_id), None)
            if item is None:
                print("Food item not found.")
                continue

            already_added = sum(
                line["quantity"] for line in order_items
                if line["item_id"] == item.item_id
            )
            if quantity + already_added > item.stock:
                print("Not enough stock available.")
                continue

            subtotal = item.price * quantity
            order_items.append({
                "item_id": item.item_id,
                "name": item.name,
                "quantity": quantity,
                "subtotal": subtotal
            })
            total += subtotal
            print("Item added to this order.")

        if not order_items:
            print("No items added. Order was not placed.")
            return

        for line in order_items:
            item = next(food for food in self.menu if food.item_id == line["item_id"])
            item.stock -= line["quantity"]

        order = FoodOrder(
            self.next_token, customer, order_items, total
        )
        self.orders.append(order)
        self.next_token += 1
        self.save_data()

        print("\nOrder placed successfully!")
        order.show_details()

    def find_order(self, token):
        return next((order for order in self.orders if order.token == token), None)

    def search_order(self):
        try:
            token = int(input("Enter order token: "))
        except ValueError:
            print("Enter a valid token number.")
            return

        order = self.find_order(token)
        if order:
            order.show_details()
        else:
            print("Order not found.")

    def update_order_status(self):
        try:
            token = int(input("Enter order token: "))
        except ValueError:
            print("Enter a valid token number.")
            return

        order = self.find_order(token)
        if order is None:
            print("Order not found.")
            return

        print("1. Preparing")
        print("2. Ready")
        print("3. Collected")
        choice = input("Choose new status: ").strip()
        status_options = {
            "1": "Preparing",
            "2": "Ready",
            "3": "Collected"
        }

        if choice not in status_options:
            print("Choose a valid status.")
            return

        new_status = status_options[choice]
        allowed = {
            "Pending": ["Preparing"],
            "Preparing": ["Ready"],
            "Ready": ["Collected"],
            "Collected": []
        }
        if new_status not in allowed.get(order.status, []):
            print("This status change is not allowed.")
            return

        order.status = new_status
        self.save_data()
        print("Order status updated to", new_status)

    def cancel_order(self):
        try:
            token = int(input("Enter order token: "))
        except ValueError:
            print("Enter a valid token number.")
            return

        order = self.find_order(token)
        if order is None:
            print("Order not found.")
            return
        if order.status != "Pending":
            print("Only pending orders can be cancelled.")
            return

        for line in order.items:
            item = next(
                (food for food in self.menu if food.item_id == line["item_id"]),
                None
            )
            if item:
                item.stock += line["quantity"]

        order.status = "Cancelled"
        self.save_data()
        print("Order cancelled and food stock updated.")

    def show_all_orders(self):
        if not self.orders:
            print("No orders found.")
            return

        for order in self.orders:
            order.show_details()

    def show_sales(self):
        sales = sum(
            order.total for order in self.orders
            if order.status == "Collected"
        )
        collected = sum(
            1 for order in self.orders if order.status == "Collected"
        )
        print("\n------ CANTEEN SALES ------")
        print("Collected orders:", collected)
        print(f"Total sales: Rs. {sales:.2f}")

    def save_data(self):
        data = {
            "next_token": self.next_token,
            "menu": [
                {
                    "item_id": item.item_id,
                    "name": item.name,
                    "price": item.price,
                    "stock": item.stock
                }
                for item in self.menu
            ],
            "orders": [
                {
                    "token": order.token,
                    "customer_name": order.customer_name,
                    "items": order.items,
                    "total": order.total,
                    "status": order.status
                }
                for order in self.orders
            ]
        }

        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
        except OSError:
            print("Could not save the canteen records.")

    def load_data(self):
        if not os.path.exists(DATA_FILE):
            return

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            for row in data.get("menu", []):
                self.menu.append(MenuItem(
                    row["item_id"], row["name"],
                    float(row["price"]), int(row["stock"])
                ))

            for row in data.get("orders", []):
                self.orders.append(FoodOrder(
                    row["token"], row["customer_name"],
                    row["items"], float(row["total"]), row["status"]
                ))

            self.next_token = max(
                int(data.get("next_token", 1)),
                max((order.token for order in self.orders), default=0) + 1
            )
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
            print("Saved data could not be read. Starting with empty records.")
            self.menu = []
            self.orders = []
            self.next_token = 1

    def run(self):
        while True:
            print("\n====== COLLEGE CANTEEN ORDER MANAGER ======")
            print("1. Add food item")
            print("2. View food menu")
            print("3. Place order")
            print("4. Search order")
            print("5. Update order status")
            print("6. Cancel pending order")
            print("7. View all orders")
            print("8. View canteen sales")
            print("9. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_menu_item()
            elif choice == "2":
                self.show_menu()
            elif choice == "3":
                self.place_order()
            elif choice == "4":
                self.search_order()
            elif choice == "5":
                self.update_order_status()
            elif choice == "6":
                self.cancel_order()
            elif choice == "7":
                self.show_all_orders()
            elif choice == "8":
                self.show_sales()
            elif choice == "9":
                self.save_data()
                print("Canteen records saved. Goodbye!")
                break
            else:
                print("Please choose a number from 1 to 9.")


if __name__ == "__main__":
    canteen = CanteenManager()
    canteen.run()
