# Generators are used for saving memories
daily_sales = [5,10,12,7,3,8,9,15]
total_cups = sum(sale for sale in daily_sales if sale > 5) # this is memory efficient operation

print(total_cups)