books = {"Python Basics": "John Smith", "Data Structures": "Alice Brown"}

books["AI Guide"] = "David Lee"

s = input("Enter book: ")
print("Found! Author:", books[s]) if s in books else print("Not found")

for b, a in books.items():
    print(b, ":", a)