quantity = int(input("Enter the number of breads: "))

if quantity < 0:
    print("Invalid quantity")
else:
    unit_price = 300
    total = quantity * unit_price

    if quantity >= 50:
        total *= 0.8  # 20% discount
    elif quantity >= 20:
        total *= 0.9  # 10% discount

    print(f"Total to pay: ${total:.0f}")



