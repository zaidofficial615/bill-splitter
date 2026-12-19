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


# Split bill equally among friends
def split_equally(total, people):

    if people <= 0:
        raise ValueError("Enter a positive number of friends")

    paisa = int(total * 100)

    each, leftover = divmod(paisa, people)

    shares = []

    for i in range(people):

        extra = 1 if i < leftover else 0

        shares.append(Decimal(each + extra) / 100)

    return shares


# Take input from user
bill = Decimal(input("Enter bill amount: "))
tip_percent = input("Enter tip percentage: ")
people = int(input("How many friends? "))

# Calculate total bill
total = add_tip(bill, tip_percent)

print(f"\nTotal with tip: Rs {total:.2f}")

# Divide bill
shares = split_equally(total, people)

for i, amount in enumerate(shares, start=1):
    print(f"Friend {i} pays Rs {amount:.2f}")

print(f"Total check: Rs {sum(shares):.2f}")