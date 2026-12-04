tea_varities = ["Black","Green","Oolong","Ginger"]
# print(tea_varities)
# Single place value to access
# print(tea_varities[1])
# print(tea_varities[-1])
tea_varities[1] = "Masala"
# print(tea_varities)
# print(tea_varities[1:2]) 
# tea_varities[1:2] = "lemon" # this val will convert to array
# print(tea_varities)
# tea_varities = ["lemon"]
tea_varities = ["Black","Green","Oolong","Ginger"]
# tea_varities[1:2] = ["lemon"]
# tea_varities[1:1] #1->not include 1
print(tea_varities[1:1])
# tea_varities[1:1] = ["test","test"] 
# print(tea_varities)
# print(tea_varities[1:3])
# tea_varities[1:3]=[] # nothing which mean delete
# print(tea_varities)

## loop in py
# for tea in tea_varities:
#     print(tea,end="-")

# if "Masala" in tea_varities:
#     print("I have Oolong tea")

# tea_varities.append("Masala") # to add val at the end
# print(tea_varities)

# if "Masala" in tea_varities:
#     print("I have Masala tea")

# pop() remove last value
# tea_varities.pop()
# print(tea_varities)
# print(tea_varities)
tea_varities.insert(1,"Masala") # shift index one position


# tea_varities_copy = tea_varities # it will have same reference in memory to avoid it
tea_varities_copy = tea_varities.copy() # in memory a new copy with diff refernce will create
# print(tea_varities_copy)
tea_varities.insert(0,"Coffee")
print(tea_varities)

## just for fun list comprehension
squared_num = [x**2 for x in range(10)]
# print(squared_num)
cube = [x**3 for x in range(10)]
# print(cube)