quantity = int(input("Enter the number of products: "))

unit_price = 2000
total = quantity * unit_price

if quantity >= 30:
    total *= 0.85  # 15% discount
elif quantity >= 10:
    total *= 0.95  # 5% discount

if total < 50000:
    total += 5000  # shipping cost

print(f"Final total: ${total:.0f}")
