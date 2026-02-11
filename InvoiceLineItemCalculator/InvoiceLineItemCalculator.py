#Elijah Figaro
#CIS 261
#Invoice Line Item Calculator

def get_price():
    """Prompt until a valid decimal (float) is entered."""
    while True:
        try:
            value = input("Enter price: ").strip()
            price = float(value)
            return price
        except ValueError:
            print("Invalid decimal number. Please try again.")

def get_quantity():
    """Prompt until a valid integer is entered."""
    while True:
        try:
            value = input("Enter quantity: ").strip()
            qty = int(value)
            return qty
        except ValueError:
            print("Invalid integer. Please try again.")

def display_line_item(price, quantity):
    total = price * quantity
    # Match sample formatting: blank line before the block, labels and values
    print()
    print("PRICE:\t\t{:.2f}".format(price))
    print("QUANTITY:\t{}".format(quantity))
    print("TOTAL:\t\t{:.2f}".format(total))

def main():
    print("The Invoice Line Item Calculator")
    while True:
        price = get_price()
        quantity = get_quantity()
        display_line_item(price, quantity)

        again = input("Enter another line item? (y/n): ").strip().lower()
        if again != 'y':
            print("\nBye!")
            break

if __name__ == "__main__":
    main()

