"""Simple online shopping cart input script."""


def main():
    print("Online Shopping Cart")
    print()

    item_name = input("Enter the item name: ")
    item_price = float(input("Enter the item price: $"))
    item_quantity = int(input("Enter the quantity: "))
    sales_tax_rate = float(input("Enter the sales tax rate as a percent: "))

    subtotal = item_price * item_quantity
    sales_tax = subtotal * (sales_tax_rate / 100)
    total_cost = subtotal + sales_tax

    print()
    print("Cart Summary")
    print(f"Item: {item_name}")
    print(f"Price: ${item_price:.2f}")
    print(f"Quantity: {item_quantity}")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Sales Tax: ${sales_tax:.2f}")
    print(f"Total Cost: ${total_cost:.2f}")


if __name__ == "__main__":
    main()
