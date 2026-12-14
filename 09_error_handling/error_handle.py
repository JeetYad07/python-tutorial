file = open('youtube.txt','w')

try:
    file.write("Chai aur code")
finally:
    file.close()

# This can be handle in more better way
with open('youtube.txt','w') as file:
    file.write("Chai Aur Python")