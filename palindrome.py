def is_palindrome(num):
    """Check whether the given number is a palindrome or not."""
    
    num_str = str(abs(num))
    
    return num_str == num_str[::-1]

if __name__ == "__main__":
    number = int(input("Enter a number: "))
    
    if is_palindrome(number):
        print(f"{number} is a palindrome")
    else:
        print(f"{number} is not a palindrome")