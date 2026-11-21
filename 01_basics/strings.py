chai = "lemon tea, ginger tea, mint tea"
chai_two = "Ginger Tea"
# print(chai[0])

# slicing and dicing
# slicing_val = chai[0:2] 
# doesn't consider last char
# slicing_val = chai[:3]
# print(slicing_val)

num_list = "0123456789"
sliced_num = num_list[0:4]
# print(f"num_lsit: {num_list} \n"
#       f"sliced_num: {sliced_num}")

chai_uppr = chai.upper()
chai_lowr = chai.lower()
chai_f = chai.find('n')
sliced_f = chai[2:6:2]
split_f = chai.split(", ") # ['Lemon', 'tea']
split_r = chai.strip() # remove extra spaces
print(chai.count("tea"))
# print(type(chai))
# print(str_join)
# print(chai.replace("l", "Ginger"))
# print(len(chai_two))
# print(split_f)
# formating
chai_type = "Masala"
quantity = 2
order = "I ordered {} cups of {} chai"
# print(order.format(quantity, chai_type))

# string from list , .join()

chai_variety = ["Lemon", "Masala", "Ginger"]
# print(", ".join(chai_variety))

chai = 'Hi There, \"I am having ginger tea" '
chai_two = 'lemon\ntea'
# print(chai_two)




