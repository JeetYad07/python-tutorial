faviourte_chais = {
    "Masala Chai","Green Tea","Lemon Tea","Masala Chai","Lemon Tea","Iced Tea"
}

unique_tea = {chai for chai in faviourte_chais}

# print(unique_tea)



receipes = {
    "Masala Chai":["ginger","cardmom","clove"],
    "Elachi Chai":["ginger","milk"],
    "Spicy Chai":["ginger","black pepper","clove"]
}

# find unique chai
unique_species = {spice for ingredients in receipes.values() for spice in ingredients}
print(unique_species)