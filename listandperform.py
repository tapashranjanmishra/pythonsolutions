my_list = [10, 20, 30, 40, 50, 60]

print("Original list:", my_list)

my_list.insert(4, 45)
print("After inserting 45 at index 4:", my_list)

my_list.pop(2)
print("After deleting value at index 2:", my_list)

my_list[0] = 15
print("After replacing value at index 0 with 15:", my_list)

my_list.append(70)
print("After appending 70 at the end:", my_list)

my_list.sort()
print("After sorting in ascending order:", my_list)

print("Reverse of the list:", my_list[::-1])