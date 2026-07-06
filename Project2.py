# -- EXPENSE TRACKER --

total = 0
count = 0

print("=== Expense Tracker ===")
print("Type 'done' when finished.\n")

while True:
    entry = input("Enter expense: ")

    if entry.lower() == 'done':
        break

    try:
        amount = float(entry)
        total = total + amount
        count = count + 1
        print(f"Running total: ₦{total:,.2f}\n")
    except ValueError:
        print("Please enter a valid number.\n")

print(f"\nExpenses entered : {count}")
print(f"Total spent      : ₦{total:,.2f}")
if count > 0:
    print(f"Average per item : ₦{total / count:,.2f}")