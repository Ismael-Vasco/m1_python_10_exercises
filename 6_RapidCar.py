hours = float(input("Enter the number of hours parked: "))

if hours < 0:
    print("Invalid number of hours")
else:
    rate = 2000
    if hours <= 5:
        total = hours * rate
    else:
        total = hours * rate + 5000  # fixed penalty
    print(f"Total to pay: ${total:.0f}")
