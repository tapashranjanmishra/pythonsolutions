marks = []
for i in range(5):
    m = int(input(f"Enter marks of student {i+1}: "))
    marks.append(m)

total = sum(marks)
average = total / len(marks)

highest = max(marks)
lowest = min(marks)
print(f"Total marks: {total}")
print(f"Average marks: {average}")
print(f"Highest marks: {highest}")
print(f"Lowest marks: {lowest}")