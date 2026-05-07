# new tip_calulcator
# with making it more Pythonic, with edge cases im not handling, and security or reliability concerns 

import math
from decimal import Decimal, ROUND_HALF_UP

def get_decimal(prompt, max_length=20):
    while True:
        try:
            raw = input(prompt).strip()
            if len(raw) > max_length:
                print(f"  Input too long (max {max_length} characters).")
                continue
            value = float(raw)
            if not math.isfinite(value):
                print("  Please enter a regular number.")
                continue
            if value <= 0:
                print("  Please enter a value greater than 0.")
                continue
            return Decimal(raw).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        except (ValueError, EOFError):
            print("  Please enter a valid number.")

def get_int(prompt, max_length=6):
    while True:
        try:
            raw = input(prompt).strip()
            if len(raw) > max_length:
                print(f"  Input too long (max {max_length} characters).")
                continue
            value = int(raw)
            if value >= 1:
                return value
            print("  Please enter at least 1 person.")
        except (ValueError, EOFError):
            print("  Please enter a whole number.")

def main():
    tip_percentages = [15, 18, 20, 25]

    print("=" * 35)
    print("    Tip Calculator")
    print("=" * 35)

    bill = get_decimal("\nEnter the bill amount: $")
    people = get_int("How many people are splitting? ")

    print(f"\nBill amount: ${bill:.2f}")
    print(f"Number of people: {people}")
    print("-" * 35)
    print(f"{'Tip %':<10} {'Tip':<10} {'Total':<10} {'Per Person':<10}")
    print("-" * 35)

    for pct in tip_percentages:
        rate = Decimal(pct) / Decimal(100)
        tip = (bill * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        total = bill + tip
        per_person = (total / people).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        print(f"{f'{pct}%':<10} ${tip:<9} ${total:<9} ${per_person:<9}")

    print("=" * 35)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n  Cancelled. Goodbye!")