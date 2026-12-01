# Reverse a String
# Problem: Reverse a string using a loop.
input_str = input("What is your name: ")
reversed_str = ""
for char in input_str: # jee
    reversed_str = char + reversed_str 
    ##
    # # "j" + "" => "j"
    #   "e" + "j"=> "ej"
    #   "e" + "ej" => "eej"
print(reversed_str)