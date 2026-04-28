def find_max_min(arr):
    """
    Find the maximum and minimum numbers in an array.
    
    Args:
        arr: List of numbers
    
    Returns:
        Tuple of (max, min)
    """
    if not arr:
        return None, None
    
    max_num = max(arr)
    min_num = min(arr)
    
    return max_num, min_num

if __name__ == "__main__":
    numbers = [45, 23, 89, 12, 56, 34, 78, 9]
    
    maximum, minimum = find_max_min(numbers)
    
    print(f"Array: {numbers}")
    print(f"Maximum: {maximum}")
    print(f"Minimum: {minimum}")