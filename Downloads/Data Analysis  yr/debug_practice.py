
sales = [1200, 2500, 1800, 3000, 1500]

total = 0

for sale in sales:
    total += sale

count = 4

average = total / count

highest = min(sales)

lowest = max(sales)

print("Total Sales:", total)
print("Transactions:", count)
print("Average Sales:", average)
print("Highest Sale:", highest)
print("Lowest Sale:", lowest)
