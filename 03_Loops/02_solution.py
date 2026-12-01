#Sum of Even Numbers
# Problem: Calculate the sum of even numbers
#  up to a given number n.

num = int(input("Please give a number: "))
sum_even = 0
for n in range(1, num+1):
    if n%2 == 0:
        sum_even += 1

print("Sum of even numbers up to n: ",sum_even)

