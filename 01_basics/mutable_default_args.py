def add_item(item,item_list = []): # bug
    item_list.append(item) # ['a']
    return item_list

# print(add_item("a")) # ['a']
# print(add_item("b")) # ['a','b'] <- surprise: same list as before 

def add_item(item, item_list=None):
    if item_list is None:
        item_list = []
    item_list.append(item)
    return item_list

print(add_item('a'))
print(add_item('b'))
