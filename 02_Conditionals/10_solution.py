#Problem: Recommend a type of pet food based on the pet's species and age.
#  (e.g., Dog: <2 years - Puppy food, Cat: >5 years - Senior cat food).

age  = 6
species = "Cat"
if species == "Dog":
    if age < 2:
        food_type = "Puppy Food"
    elif age > 5:
        food_type = "Adult Food"
    elif age > 7:
        food_type = "Senior Dog Food"
else:
    if age < 2:
            food_type = "Kitten Food"
    elif age > 5:
            food_type = "Adult Food"
    elif age > 7:
            food_type = "Senior Cat Food"
print(food_type)