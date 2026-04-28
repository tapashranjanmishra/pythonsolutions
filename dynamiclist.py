class DynamicList:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def remove(self, item):
        if item in self.items:
            self.items.remove(item)

    def get(self, index):
        return self.items[index] if 0 <= index < len(self.items) else None

    def size(self):
        return len(self.items)

    def __str__(self):
        return str(self.items)


if __name__ == "__main__":
    dl = DynamicList()
    for v in (10, 20, 30, 40):
        dl.add(v)

    print("List after adding items:", dl)
    print("Size:", dl.size())
    print("Item at index 2:", dl.get(2))

    dl.remove(20)
    print("List after removing 20:", dl)
    print("Size:", dl.size())
