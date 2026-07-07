"""
A point-of-sale style receipt printer. You key in line items, it applies a
discount and sales tax, then lays everything out as a tidy aligned invoice.
"""
from datetime import datetime

TAX_RATE = 0.08  # 8%


def main():
    print("=== Billing System ===")
    shop = input("Shop name: ").strip() or "My Shop"
    customer = input("Customer name: ").strip() or "Walk-in Customer"

    items = []
    while True:
        name = input("\nItem name (blank to finish): ").strip()
        if not name:
            break
        try:
            price = float(input("  Price per unit: "))
            qty = int(input("  Quantity: "))
        except ValueError:
            print("  Invalid number, item skipped.")
            continue
        items.append((name, price, qty))

    if not items:
        print("No items billed.")
        return

    try:
        discount_pct = float(input("Discount %% (0 for none): ") or 0)
    except ValueError:
        discount_pct = 0

    subtotal = sum(price * qty for _, price, qty in items)
    discount = subtotal * discount_pct / 100
    tax = (subtotal - discount) * TAX_RATE
    total = subtotal - discount + tax

    width = 46
    print("\n" + "=" * width)
    print(shop.center(width))
    print(datetime.now().strftime("%Y-%m-%d %H:%M").center(width))
    print("=" * width)
    print(f"Customer: {customer}")
    print("-" * width)
    print(f"{'Item':<20}{'Price':>8}{'Qty':>6}{'Total':>10}")
    print("-" * width)
    for name, price, qty in items:
        print(f"{name[:19]:<20}{price:>8.2f}{qty:>6}{price * qty:>10.2f}")
    print("-" * width)
    print(f"{'Subtotal':<34}{subtotal:>10.2f}")
    print(f"{'Discount (' + str(discount_pct) + '%)':<34}{-discount:>10.2f}")
    print(f"{'Tax (' + str(int(TAX_RATE * 100)) + '%)':<34}{tax:>10.2f}")
    print("=" * width)
    print(f"{'TOTAL':<34}{total:>10.2f}")
    print("=" * width)
    print("Thank you for shopping!".center(width))


if __name__ == "__main__":
    main()
