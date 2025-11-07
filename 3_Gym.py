days = int(input("How many days did you train this week? "))

if days >= 4:
    print("Excellent discipline!")
    print("You earned 1 energy point.")
elif days >= 2:
    print("Good, but you can do better.")
else:
    print("Don't give up! You can improve.")
