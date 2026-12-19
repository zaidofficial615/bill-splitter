from decimal import Decimal, ROUND_HALF_UP

PAISA = Decimal("0.01")


# Convert amount into two decimal places
def to_money(value):
    return Decimal(value).quantize(
        PAISA, rounding=ROUND_HALF_UP
    )


# Calculate bill with tip
def add_tip(bill, tip_percent):
    tip = Decimal(tip_percent) / 100
    return to_money(bill * (1 + tip))


# Take input from user
bill = Decimal(input("Enter bill amount: "))
tip_percent = input("Enter tip percentage: ")

# Calculate total bill
total = add_tip(bill, tip_percent)

print(f"Total with tip: Rs {total:.2f}")