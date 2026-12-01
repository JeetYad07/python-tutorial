# Function Returning Multiple Values
# Problem: Create a function that returns both the area and circumference
#  of a circle given its radius.

def circle(p1,p2):
    return p1(p2)

def area(r):
    return 3.14 * (r ** 2)

def circumference(r):
    return 2 * 3.14 * r

# print(area(2))
# print(circumference(2))

area_of_circle = circle(area,2)
print("Area of a circle:",area_of_circle)
circumference_of_circle = circle(circumference,4)
print("Circumfernece of circle:",circumference_of_circle)