#dictionary key,val given by user
chai_types = {"Masala":"Spice", "Ginger":"Zesty","Green":"Fresh"}
# print(chai_types)
# access particular val
# print(chai_types["Masala"])
# chai_types["Green"] = "Refresh"
# print(chai_types)
# print(chai_types.get("Ginger"))

# access key val in dic
# for chai in chai_types:
#     print(chai) # Give key

# for chai in chai_types:
#     print(chai,chai_types[chai]) # access key, val

for key, value in chai_types.items():
    print(key,value)
# print(len(chai_types)) # 3 items(key,val)

# to add any val
# chai_types["Earl Grey"] = "Citrus"
# print(chai_types)

# # remove -> we have to tell key to remove as we don't have any order here
# chai_types.pop("Masala")
# print(chai_types)

# chai_types.popitem() # remove last item
# print(chai_types)

# # del -> remove refernce from memory
# del chai_types["Green"]
# print(chai_types)


#Matrix
tea_shop = {
    "chai":{"Masala":"Spicy","Ginger":"Zesty"},
    "tea":{"Black":"Strong","Green":"Mild"}
}
# print(tea_shop)
# print(tea_shop["chai"]) accessing first item using key
# print(tea_shop["chai"]["Ginger"])

# squared_num = {x:x**2 for x in range(6)}
# print(squared_num)
# # to remove all val, method=> clear()
# squared_num.clear()
# # print(squared_num)

keys = ["Masala","Ginger","Lemon"]
# print(keys)
default_val = "Delicious"
# new_dic = dict.fromkeys(keys,default_val)
# print(new_dic)
# new_dic = dict.fromkeys(keys,keys)
# print(new_dic)