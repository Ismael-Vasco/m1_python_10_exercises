is_student = input("Are you a student? (yes/no): ").lower()
coupon = input("Do you have a coupon? (enter code or 'no'): ").upper()

price = 25000

if is_student == "yes":
    price *= 0.85  # 15% student discount
    if coupon == "LIBRO10":
        price *= 0.9  # Additional 10% off
elif coupon == "LIBRO10":
    print("Coupon not valid if you're not a student.")

print(f"Total to pay: ${price:.0f}")
