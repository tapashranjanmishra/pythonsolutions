
class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        """Add an item to the rear of the queue"""
        self.items.append(item)
    
    def dequeue(self):
        """Remove and return the front item from the queue"""
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def is_empty(self):
        """Check if the queue is empty"""
        return len(self.items) == 0
    
    def size(self):
        """Return the size of the queue"""
        return len(self.items)
    
    def display(self):
        """Display all items in the queue"""
        print(self.items)

if __name__ == "__main__":
    q = Queue()
    
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    
    print("Queue:", end=" ")
    q.display()
    
    print("Dequeue:", q.dequeue())
    print("Queue size:", q.size())
    
    print("Queue:", end=" ")
    q.display()