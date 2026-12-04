# Function Returning Multiple Values
# Problem: Create a function that returns both the area and circumference
#  of a circle given its radius.
import math
# def circle(p1,p2):
#     return p1(p2)

# def area(r):
#     return math.pi * (r ** 2)

# def circumference(r):
#     return 2 * math.pi * r

# print(area(2))
# print(circumference(2))

# area_of_circle = circle(area,2)
# print("Area of a circle:",area_of_circle)
# circumference_of_circle = circle(circumference,4)
# print("Circumfernece of circle:",circumference_of_circle)

def circle_status(radius):
   area =  math.pi * (radius ** 2)
   circumference = 2 * math.pi * radius
   return area, circumference

a, c = circle_status(4)
print("Area:",round(a,2) , "Circum: ", round(c,2))