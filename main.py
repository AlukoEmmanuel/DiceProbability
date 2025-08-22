import random

# Roll the dice
dice_roll = random.randint(1, 6)

# Probability of getting a 6
probability = 1/6
print("Probability of getting a 6 is:", probability)

# Check the dice roll
print("You rolled:", dice_roll)
if dice_roll == 6:
    print("Game can be started!")
else:
    print("Roll again.")
