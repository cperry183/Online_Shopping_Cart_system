"""Online shopping cart classes for the final project."""


class ItemToPurchase:
    """Represents one purchasable item in a shopping cart."""

    def __init__(self, name="none", price=0, quantity=0, description="none"):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.description = description

    def print_item_cost(self):
        """Print and return this item's total cost."""
        item_cost = self.price * self.quantity
        print(f"{self.name} {self.quantity} @ ${self.price} = ${item_cost}")
        return item_cost


class ShoppingCart:
    """Stores and manages a customer's shopping cart."""

    def __init__(self, customer_name="none", current_date="January 1, 2016"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []

    def add_item(self, item):
        """Add an ItemToPurchase object to the cart."""
        self.cart_items.append(item)

    def remove_item(self, item_name):
        """Remove an item by name, or print a message if it is not found."""
        for index, item in enumerate(self.cart_items):
            if item.name == item_name:
                del self.cart_items[index]
                return

        print("Item not found in cart. Nothing removed.")

    def modify_item(self, modified_item):
        """Update an existing cart item using non-default values."""
        for item in self.cart_items:
            if item.name == modified_item.name:
                if modified_item.description != "none":
                    item.description = modified_item.description
                if modified_item.price != 0:
                    item.price = modified_item.price
                if modified_item.quantity != 0:
                    item.quantity = modified_item.quantity
                return

        print("Item not found in cart. Nothing modified.")

    def get_num_items(self):
        """Return the total quantity of all items in the cart."""
        return sum(item.quantity for item in self.cart_items)

    def get_cost_of_cart(self):
        """Return the total cost of all items in the cart."""
        return sum(item.price * item.quantity for item in self.cart_items)

    def print_total(self):
        """Print the cart total in assignment format."""
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print(f"Number of Items: {self.get_num_items()}")
        print()

        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        else:
            for item in self.cart_items:
                item.print_item_cost()

        print()
        print(f"Total: ${self.get_cost_of_cart()}")

    def print_descriptions(self):
        """Print every item's name and description."""
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print()
        print("Item Descriptions")

        for item in self.cart_items:
            print(f"{item.name}: {item.description}")


if __name__ == "__main__":
    cart = ShoppingCart("John Doe", "February 1, 2016")
    cart.add_item(ItemToPurchase("Nike Romaleos", 189, 2, "Volt color, Weightlifting shoes"))
    cart.add_item(ItemToPurchase("Chocolate Chips", 3, 5, "Semi-sweet"))
    cart.add_item(ItemToPurchase("Powerbeats 2 Headphones", 128, 1, "Bluetooth headphones"))
    cart.print_total()
    print()
    cart.print_descriptions()
