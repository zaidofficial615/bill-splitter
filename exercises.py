from decimal import Decimal, ROUND_HALF_UP


# Exercise 1: Arithmetic Operators

print("Exercise 1")

print("7 / 2 =", 7 / 2)
print("7 // 2 =", 7 // 2)
print("-7 // 2 =", -7 // 2)
print("7 % 3 =", 7 % 3)
print("divmod(17, 5) =", divmod(17, 5))
print("2 ** 100 =", 2 ** 100)


# Exercise 2: Missing Paisa Using Float

print("\nExercise 2")

bill = 100
people = 3

each = round(bill / people, 2)
total = each * people

print("Each person pays:", each)
print(f"Total collected: {total:.2f}")
print(f"Missing amount: {bill - total:.2f}")


# Exercise 3: Add Sales Tax Before Tip

print("\nExercise 3")

bill = Decimal("1000")

# Calculate 16% sales tax
tax = bill * Decimal("0.16")

bill_with_tax = bill + tax

# Calculate 10% tip after tax
tip = bill_with_tax * Decimal("0.10")

total = (bill_with_tax + tip).quantize(
    Decimal("0.01"), rounding=ROUND_HALF_UP
)

print("Original bill:", bill)
print(f"Sales tax: {tax:.2f}")
print(f"Tip: {tip:.2f}")
print(f"Final bill: Rs {total:.2f}")


# Exercise 4: Decimal and Float Difference

print("\nExercise 4")

print(Decimal(0.1))
print(Decimal("0.1"))

# Explanation:
# Decimal(0.1) converts an approximate binary float.
# Decimal("0.1") creates the exact decimal value.
# Therefore, both give different results.
