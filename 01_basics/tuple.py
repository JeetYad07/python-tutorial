# list -> mutuable in memory
# tuple -> immutable
tea = ("Ginger","Lemon","Masala")
# print(tea)
# print(tea[0])
# print(tea[1])
# tea[1]="Black" # 'tuple' object does not support item assignment
# print(tea)
# print(tea[1:3])
# print(len(tea))

more_tea = ("Herbal","Earl Grey","Herbal")
all_tea = more_tea + tea
# print(all_tea)
# if "Masala" in all_tea:
#     print("I have Masala tea")
# print(more_tea.count("Herbal"))\

(ginger,lemon,masala) = tea # this is called destructing in JS
print(ginger)
# print(type(tea))

