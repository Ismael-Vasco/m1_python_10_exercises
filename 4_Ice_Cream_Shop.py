flavor = input("Enter the flavor (chocolate/vanilla): ").lower()

if flavor == "chocolate":
    price = 4000
elif flavor == "vanilla":
    price = 3500
else:
    print("Flavor not available.")
    exit()

topping = input("Do you want a topping? (yes/no): ").lower()
if topping == "yes":
    price += 1000

print(f"Total to pay: ${price}")
