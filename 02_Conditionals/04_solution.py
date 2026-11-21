# Determine if a fruit is ripe, overripe,
# or unripe based on its color. 
# (e.g., Banana: Green - Unripe, Yellow - Ripe, Brown - Overripe)

fruit = "Banana"
color = "Yellow"


if fruit == "Banana":
    if color == "Green":
        fruit_condition = "Unripe"
    elif color == "Yellow":
        fruit_condition = "Ripe"
    elif color == "Brown":
        fruit_condition = "Overripe"

print(fruit_condition)
        
