"""
Online Shopping Cart - Part 2
CSC500 Module 6 Portfolio Milestone
"""


class ItemToPurchase:
    """Represents a single item in the shopping cart."""

    def __init__(self, item_name="none", item_price=0.0, item_quantity=0, item_description="none"):
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description

    def print_item_cost(self):
        total = self.item_price * self.item_quantity
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price:.2f} = ${total:.2f}")


class ShoppingCart:
    """Manages a collection of ItemToPurchase objects."""

    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []  # list of ItemToPurchase objects

    def add_item(self, item):
        """Adds an ItemToPurchase object to cart_items."""
        self.cart_items.append(item)

    def remove_item(self, item_name):
        """Removes item by name. Prints message if not found."""
        for item in self.cart_items:
            if item.item_name == item_name:
                self.cart_items.remove(item)
                return
        print("Item not found in cart. Nothing removed.")

    def modify_item(self, modified_item):
        """Updates attributes of a matching cart item."""
        for item in self.cart_items:
            if item.item_name == modified_item.item_name:
                if modified_item.item_quantity != 0:
                    item.item_quantity = modified_item.item_quantity
                if modified_item.item_price != 0.0:
                    item.item_price = modified_item.item_price
                if modified_item.item_description != "none":
                    item.item_description = modified_item.item_description
                return
        print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        """Returns total quantity of all items."""
        return sum(item.item_quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        """Returns total cost of all items."""
        return sum(item.item_price * item.item_quantity for item in self.cart_items)

    def print_total(self):
        """Displays the full cart contents or SHOPPING CART IS EMPTY."""
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print(f"Number of Items: {self.get_num_items_in_cart()}")
        print()
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item.print_item_cost()
        print()
        print(f"Total: ${self.get_cost_of_cart():.2f}")

    def print_descriptions(self):
        """Displays the name and description of every item."""
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print()
        print("Item Descriptions")
        for item in self.cart_items:
            print(f"{item.item_name}: {item.item_description}")


def print_menu(cart):
    """
    Displays a menu-driven interface for interacting with the shopping cart.
    Loops until the user selects 'q'.
    """
    menu = (
        "\nSHOPPING CART MENU\n"
        "a - Add item to cart\n"
        "r - Remove item from cart\n"
        "c - Change item quantity\n"
        "i - Output items' descriptions\n"
        "o - Output shopping cart\n"
        "q - Quit\n"
    )

    while True:
        print(menu)
        choice = input("Choose an option: ").strip().lower()

        if choice == 'a':
            print("\nADD ITEM TO CART")
            name = input("Enter the item name:\n").strip()
            description = input("Enter the item description:\n").strip()
            price = float(input("Enter the item price:\n").strip())
            quantity = int(input("Enter the item quantity:\n").strip())
            new_item = ItemToPurchase(name, price, quantity, description)
            cart.add_item(new_item)

        elif choice == 'r':
            print("\nREMOVE ITEM FROM CART")
            name = input("Enter name of item to remove:\n").strip()
            cart.remove_item(name)

        elif choice == 'c':
            print("\nCHANGE ITEM QUANTITY")
            name = input("Enter the item name:\n").strip()
            quantity = int(input("Enter the new quantity:\n").strip())
            modified = ItemToPurchase(item_name=name, item_quantity=quantity)
            cart.modify_item(modified)

        elif choice == 'i':
            print("\nOUTPUT ITEMS' DESCRIPTIONS")
            cart.print_descriptions()

        elif choice == 'o':
            print("\nOUTPUT SHOPPING CART")
            cart.print_total()

        elif choice == 'q':
            break

        else:
            print("Invalid option. Please choose a, r, c, i, o, or q.")


def main():
    print("Enter customer's name:")
    customer_name = input().strip()
    print("Enter today's date:")
    current_date = input().strip()
    print()
    print(f"Customer name: {customer_name}")
    print(f"Today's date: {current_date}")

    cart = ShoppingCart(customer_name, current_date)
    print_menu(cart)


if __name__ == "__main__":
    main()
