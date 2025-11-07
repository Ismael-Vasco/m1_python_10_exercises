menu = 12000
drink = input("Would you like a drink? (yes/no): ").lower()

if drink == "yes":
    total = menu + 3000
else:
    total = menu

tax = total * 0.08
total_with_tax = total + tax

print(f"Total including 8% tax: ${total_with_tax:.0f}")
