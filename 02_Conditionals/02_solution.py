#Movie Ticket Pricing:
# Problem: Movie tickets are priced based on age: 
# $12 for adults (18 and over), $8 for children. 
# Everyone gets a $2 discount on Wednesday.
# movie_ticket_price = 
# discount = "$2"
# age = int(input("Please tell me your age: "))
# day = input("Please tell me the day: ")
# if day == "Wednesday":
#     if age >= 18:
#         movie_ticket_price = "$10"
#     elif age < 18:
#         movie_ticket_price = "$6"
# else:
#     if age >= 18:
#         movie_ticket_price = "$12"
#     elif age < 18:
#         movie_ticket_price = "$8"

# print(f"Total Charge to pay: {movie_ticket_price}")


## Shorter form to write
age = 22
day = "Wednesday"

price = 12 if age >=18 else 8 

if day == "Wednesday":
    price = price - 2

print("Ticket price for you is $",price)
