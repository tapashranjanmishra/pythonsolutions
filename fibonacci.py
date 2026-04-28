def fibonacci(n):
    """Generate Fibonacci series up to n terms"""
    fib_series = []
    a, b = 0, 1
    
    for _ in range(n):
        fib_series.append(a)
        a, b = b, a + b
    
    return fib_series

num_terms = int(input("Enter the number of terms: "))

result = fibonacci(num_terms)
print(f"Fibonacci series up to {num_terms} terms:")
print(result)
