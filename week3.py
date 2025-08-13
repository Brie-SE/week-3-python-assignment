def calculate_discount(price, discount_percent):
    """
    Return the final price after applying discount if discount_percent >= 20,
    otherwise return the original price (no discount applied).

    price: float, must be >= 0
    discount_percent: float between 0 and 100
    """
    if discount_percent >= 20:
        return price * (1 - (discount_percent / 100))
    else:
        return price


# Simple tests to check function correctness
assert calculate_discount(100, 19.9) == 100
assert abs(calculate_discount(100, 20) - 80) < 1e-9
assert abs(calculate_discount(2500, 35) - 1625) < 1e-9


def main():
    try:
        price_input = input("Enter the original price: ")
        discount_input = input("Enter the discount percentage (0–100): ")

        price = float(price_input)
        discount_percent = float(discount_input)

        # Basic validation
        if price < 0:
            print("Error: price cannot be negative.")
            return
        if discount_percent < 0 or discount_percent > 100:
            print("Error: discount percentage must be between 0 and 100.")
            return

        final_price = calculate_discount(price, discount_percent)

        if discount_percent >= 20:
            print(f"Final price after {discount_percent}% discount: KSh {final_price:,.2f}")
        else:
            print(f"No discount applied (discount < 20%). Final price: KSh {final_price:,.2f}")

    except ValueError:
        print("Error: please enter numbers only for price and discount.")


if __name__ == "__main__":
    main()

