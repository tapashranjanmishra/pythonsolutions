prices = ()

for i in range(5):
    p = float(input(f"Enter price of product {i+1}: "))
    prices = prices + (p,)

total = sum(prices)

maximum = max(prices)

sorted_prices = tuple(sorted(prices))

print("Prices Tuple:", prices)
print("Total Price:", total)
print("Maximum Price:", maximum)
print("Sorted Prices:", sorted_prices)