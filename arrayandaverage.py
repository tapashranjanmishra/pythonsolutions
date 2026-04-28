arr = []

print("Enter 10 numbers:")
for i in range(10):
    num = float(input(f"Element {i+1}: "))
    arr.append(num)

total_sum = sum(arr)

average = total_sum / len(arr)

print(f"\nArray: {arr}")
print(f"Sum: {total_sum}")
print(f"Average: {average}")