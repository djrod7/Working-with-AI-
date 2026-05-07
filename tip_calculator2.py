# first one was repeatitive 
# try/except functions
# code organization - main()
# working still works
# Edge case - crashed when typed 0. 
# Edge case 2 - floating point precision isnt suitabe for money
#works

# more Pythonic 
def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a valid number.")

def get_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 1:
                return value
            print("  Please enter at least 1 person.")
        except ValueError:
            print("  Please enter a whole number.")

def main():
    tip_percentages = [15, 18, 20, 25]

    print("=" * 35)
    print("    Tip Calculator")
    print("=" * 35)

    bill = get_float("\nEnter the bill amount: $")
    people = get_int("How many people are splitting? ")

    print(f"\nBill amount: ${bill:.2f}")
    print(f"Number of people: {people}")
    print("-" * 35)
    print(f"{'Tip %':<10} {'Tip':<10} {'Total':<10} {'Per Person':<10}")
    print("-" * 35)

    for pct in tip_percentages:
        tip = bill * (pct / 100)
        total = bill + tip
        per_person = total / people
        print(f"{f'{pct}%':<10} ${tip:<9.2f} ${total:<9.2f} ${per_person:<9.2f}")

    print("=" * 35)

if __name__ == "__main__":
    main()