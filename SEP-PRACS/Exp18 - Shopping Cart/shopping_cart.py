"""
Experiment 18 - Shopping Cart System with discount and bill calculation

Rules
  * Subtotal        = sum of (price x quantity) for every item
  * Slab discount   : subtotal >= 5000 -> 15%,  >= 2000 -> 10%,  >= 1000 -> 5%,  otherwise 0%
  * GST             : 18% of the amount after discount
  * Delivery charge : Rs 50 if the amount after discount is below Rs 500, otherwise free
  * Final bill      = amount after discount + GST + delivery charge

Run:  python3 shopping_cart.py
"""

GST_RATE = 0.18
DELIVERY_CHARGE = 50
FREE_DELIVERY_FROM = 500


def add_item(cart, name, price, quantity):
    """Validate one item and add it to the cart (a list of dicts)."""
    if not name.strip():
        raise ValueError("Item name cannot be empty")
    if price <= 0:
        raise ValueError("Price must be greater than 0")
    if quantity < 1 or int(quantity) != quantity:
        raise ValueError("Quantity must be a whole number of at least 1")
    cart.append({"name": name.strip(), "price": float(price), "qty": int(quantity)})


def calc_subtotal(cart):
    return sum(item["price"] * item["qty"] for item in cart)


def discount_rate(subtotal):
    """Slab-based discount rate."""
    if subtotal >= 5000:
        return 0.15
    elif subtotal >= 2000:
        return 0.10
    elif subtotal >= 1000:
        return 0.05
    else:
        return 0.0


def calc_bill(cart):
    """Return every figure on the bill, rounded to 2 decimal places."""
    if not cart:
        raise ValueError("Cart is empty")
    subtotal = calc_subtotal(cart)
    rate = discount_rate(subtotal)
    discount = subtotal * rate
    after_discount = subtotal - discount
    gst = after_discount * GST_RATE
    delivery = DELIVERY_CHARGE if after_discount < FREE_DELIVERY_FROM else 0
    total = after_discount + gst + delivery
    r = lambda x: round(x + 1e-9, 2)          # tiny nudge so .5 paise always rounds up
    return {"subtotal": r(subtotal), "rate": rate, "discount": r(discount),
            "after_discount": r(after_discount), "gst": r(gst),
            "delivery": delivery, "total": r(total)}


def format_bill(cart, bill):
    lines = ["=" * 46, f"{'BILL':^46}", "=" * 46,
             f"{'Item':<18}{'Price':>9}{'Qty':>5}{'Amount':>14}", "-" * 46]
    for it in cart:
        lines.append(f"{it['name'][:18]:<18}{it['price']:>9.2f}{it['qty']:>5}{it['price'] * it['qty']:>14.2f}")
    lines += ["-" * 46,
              f"{'Subtotal':<32}{bill['subtotal']:>14.2f}",
              f"{'Discount (' + str(int(bill['rate'] * 100)) + '%)':<32}{-bill['discount']:>14.2f}",
              f"{'Amount after discount':<32}{bill['after_discount']:>14.2f}",
              f"{'GST (18%)':<32}{bill['gst']:>14.2f}",
              f"{'Delivery charge':<32}{bill['delivery']:>14.2f}",
              "=" * 46,
              f"{'TOTAL PAYABLE (Rs)':<32}{bill['total']:>14.2f}",
              "=" * 46]
    return "\n".join(lines)


def main():
    cart = []
    while True:
        print("\n--- SHOPPING CART MENU ---")
        print("1. Add item   2. View cart   3. Checkout   4. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            name = input("Item name: ")
            try:
                price = float(input("Price (Rs): "))
                qty = float(input("Quantity: "))
                add_item(cart, name, price, qty)
                print(f"Added {int(qty)} x {name.strip()} to the cart.")
            except ValueError as e:
                print("Invalid item:", e)
        elif choice == "2":
            if not cart:
                print("Cart is empty.")
            for i, it in enumerate(cart, 1):
                print(f"{i}. {it['name']} - Rs {it['price']:.2f} x {it['qty']}")
        elif choice == "3":
            if not cart:
                print("Cart is empty. Add items before checkout.")
                continue
            print(format_bill(cart, calc_bill(cart)))
            print("Thank you for shopping!")
            break
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
