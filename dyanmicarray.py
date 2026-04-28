class DynamicArray:
    def __init__(self):
        self.n = 0
        self.capacity = 1
        self.arr = [None] * self.capacity
    
    def append(self, x):
        if self.n == self.capacity:
            self._resize()
        self.arr[self.n] = x
        self.n += 1
    
    def _resize(self):
        self.capacity *= 2
        new_arr = [None] * self.capacity
        for i in range(self.n):
            new_arr[i] = self.arr[i]
        self.arr = new_arr
    
    def insert(self, index, x):
        if index < 0 or index > self.n:
            raise IndexError("Index out of range")
        if self.n == self.capacity:
            self._resize()
        for i in range(self.n, index, -1):
            self.arr[i] = self.arr[i - 1]
        self.arr[index] = x
        self.n += 1
    
    def remove(self, index):
        if index < 0 or index >= self.n:
            raise IndexError("Index out of range")
        for i in range(index, self.n - 1):
            self.arr[i] = self.arr[i + 1]
        self.n -= 1
    
    def __getitem__(self, index):
        if index < 0 or index >= self.n:
            raise IndexError("Index out of range")
        return self.arr[index]
    
    def __len__(self):
        return self.n
    
    def __str__(self):
        return str(self.arr[:self.n])

if __name__ == "__main__":
    da = DynamicArray()
    da.append(10)
    da.append(20)
    da.append(30)
    print(da) 
    da.insert(1, 15)
    print(da) 
    da.remove(2)
    print(da)