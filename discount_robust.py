#!/usr/bin/env python3
# discount_robust.py — Robust version with input validation and clear messages

def calculate_discount(price, discount_percent):
    """Return final price after applying discount if discount >= 20%, else original price."""
    if discount_percent >= 20:
        return price * (1 - discount_percent / 100)
    return price

def read_price():
    """Prompt until the user provides a valid non-negative number for price."""
    while True:
        raw = input("Enter the original price (>= 0): ").strip()
        try:
            value = float(raw)
            if value < 0:
                print("Price cannot be negative. Try again.")
            else:
                return value
        except ValueError:
            print("Please enter a valid number (e.g., 199.99).")

def read_percent():
    """Prompt until the user provides a valid percent between 0 and 100."""
    while True:
        raw = input("Enter the discount percentage (0 to 100): ").strip()
        try:
            value = float(raw)
            if not (0 <= value <= 100):
                print("Discount must be between 0 and 100. Try again.")
            else:
                return value
        except ValueError:
            print("Please enter a valid number (e.g., 25).")

def main():
    print("=== Discount Calculator ===")
    price = read_price()
    discount_percent = read_percent()
    final = calculate_discount(price, discount_percent)

    if final != price:
        print(f"Final price after {discount_percent:.2f}% discount: {final:.2f}")
    else:
        print(f"Discount below 20%. Original price: {price:.2f}")

if __name__ == "__main__":
    main()
