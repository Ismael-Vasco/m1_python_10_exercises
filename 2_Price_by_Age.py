age = int(input("Enter your age: "))

if age < 0:
    print("Error: invalid age")
elif age < 5:
    print("Free entry")
elif age <= 11:
    print("Ticket price: $5,000")
elif age <= 59:
    print("Ticket price: $8,000")
else:
    print("Ticket price: $4,000 (senior discount)")
