technical = float(input("Enter technical test score (0.0 - 5.0): "))
logic = float(input("Enter logic test score (0.0 - 5.0): "))

if not (0 <= technical <= 5) or not (0 <= logic <= 5):
    print("Error: scores out of range")
else:
    final_score = (technical * 0.7) + (logic * 0.3)
    print(f"Final score: {final_score}")

    if final_score >= 3:
        print("Result: Passed")
    elif final_score >= 2 and final_score < 3:
        print("Result: Review")
    else:
        print("Result: Failed")
