age = int(input("Enter your age: "))
has_id = input("Do you have your ID? (yes/no): ").lower()

if age < 18:
    print("Access denied")
elif has_id == "yes":
    print("You may enter")
else:
    print("You must show your ID")
