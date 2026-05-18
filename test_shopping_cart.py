import io
import unittest
from contextlib import redirect_stdout

from shopping_cart import ItemToPurchase, ShoppingCart


class TestItemToPurchase(unittest.TestCase):
    def test_defaults(self):
        item = ItemToPurchase()

        self.assertEqual(item.name, "none")
        self.assertEqual(item.price, 0)
        self.assertEqual(item.quantity, 0)
        self.assertEqual(item.description, "none")

    def test_print_item_cost_outputs_total(self):
        item = ItemToPurchase("Bottled Water", 1, 10, "Spring water")
        output = io.StringIO()

        with redirect_stdout(output):
            total = item.print_item_cost()

        self.assertEqual(total, 10)
        self.assertEqual(output.getvalue(), "Bottled Water 10 @ $1 = $10\n")


class TestShoppingCart(unittest.TestCase):
    def test_add_remove_and_count_items(self):
        cart = ShoppingCart("Jane Doe", "May 18, 2026")
        cart.add_item(ItemToPurchase("Notebook", 4, 2, "College ruled"))
        cart.add_item(ItemToPurchase("Pen", 2, 3, "Black ink"))

        self.assertEqual(cart.get_num_items(), 5)

        cart.remove_item("Notebook")

        self.assertEqual(cart.get_num_items(), 3)
        self.assertEqual(cart.cart_items[0].name, "Pen")

    def test_remove_missing_item_prints_message(self):
        cart = ShoppingCart()
        output = io.StringIO()

        with redirect_stdout(output):
            cart.remove_item("Missing")

        self.assertEqual(output.getvalue(), "Item not found in cart. Nothing removed.\n")

    def test_modify_item_updates_only_non_default_values(self):
        cart = ShoppingCart()
        cart.add_item(ItemToPurchase("Shirt", 25, 1, "Cotton"))

        cart.modify_item(ItemToPurchase("Shirt", quantity=3))

        self.assertEqual(cart.cart_items[0].name, "Shirt")
        self.assertEqual(cart.cart_items[0].price, 25)
        self.assertEqual(cart.cart_items[0].quantity, 3)
        self.assertEqual(cart.cart_items[0].description, "Cotton")

    def test_modify_missing_item_prints_message(self):
        cart = ShoppingCart()
        output = io.StringIO()

        with redirect_stdout(output):
            cart.modify_item(ItemToPurchase("Missing", 10, 1, "Unknown"))

        self.assertEqual(output.getvalue(), "Item not found in cart. Nothing modified.\n")

    def test_get_cost_of_cart(self):
        cart = ShoppingCart()
        cart.add_item(ItemToPurchase("Book", 12, 2, "Paperback"))
        cart.add_item(ItemToPurchase("Bookmark", 1, 3, "Magnetic"))

        self.assertEqual(cart.get_cost_of_cart(), 27)

    def test_print_total_with_items(self):
        cart = ShoppingCart("Jane Doe", "May 18, 2026")
        cart.add_item(ItemToPurchase("Book", 12, 2, "Paperback"))
        output = io.StringIO()

        with redirect_stdout(output):
            cart.print_total()

        self.assertEqual(
            output.getvalue(),
            "Jane Doe's Shopping Cart - May 18, 2026\n"
            "Number of Items: 2\n"
            "\n"
            "Book 2 @ $12 = $24\n"
            "\n"
            "Total: $24\n",
        )

    def test_print_total_empty_cart(self):
        cart = ShoppingCart("Jane Doe", "May 18, 2026")
        output = io.StringIO()

        with redirect_stdout(output):
            cart.print_total()

        self.assertEqual(
            output.getvalue(),
            "Jane Doe's Shopping Cart - May 18, 2026\n"
            "Number of Items: 0\n"
            "\n"
            "SHOPPING CART IS EMPTY\n"
            "\n"
            "Total: $0\n",
        )

    def test_print_descriptions(self):
        cart = ShoppingCart("Jane Doe", "May 18, 2026")
        cart.add_item(ItemToPurchase("Book", 12, 2, "Paperback"))
        output = io.StringIO()

        with redirect_stdout(output):
            cart.print_descriptions()

        self.assertEqual(
            output.getvalue(),
            "Jane Doe's Shopping Cart - May 18, 2026\n"
            "\n"
            "Item Descriptions\n"
            "Book: Paperback\n",
        )


if __name__ == "__main__":
    unittest.main()
