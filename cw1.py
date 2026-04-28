marks = []

for i in range(5):
    m = int(input(f"Enter marks of student {i+1}: "))
    marks.append(m)

average = sum(marks) / len(marks)

highest = max(marks)
lowest = min(marks)

print("Marks List:", marks)
print("Average Marks:", average)
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)  