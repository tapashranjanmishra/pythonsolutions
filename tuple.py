def tuple_conversion_function(data):
    """
    Convert the given data into a tuple.
    
    This function takes input data of various types (list, set, string, etc.)
    and converts it into a tuple representation.
    
    Args:
        data: Input data to be converted into a tuple. Can be any iterable
              such as list, set, string, or dict.
    
    Returns:
        tuple: A tuple containing the elements from the input data.
               If data is a dict, returns a tuple of its keys.
    
    Raises:
        TypeError: If the input data is not iterable.
    
    Examples:
        >>> tuple_conversion_function([1, 2, 3])
        (1, 2, 3)
        
        >>> tuple_conversion_function("hello")
        ('h', 'e', 'l', 'l', 'o')
        
        >>> tuple_conversion_function({1, 2, 3})
        (1, 2, 3)
    """
    if isinstance(data, dict):
        return tuple(data.keys())
    elif hasattr(data, '__iter__'):
        return tuple(data)
    else:
        raise TypeError("Input data must be an iterable type.")

if __name__ == "__main__":
    print(tuple_conversion_function([1, 2, 3]))  
    print(tuple_conversion_function("hello"))    
    print(tuple_conversion_function({1, 2, 3}))  
    print(tuple_conversion_function({'a': 1, 'b': 2})) 
    try:
        print(tuple_conversion_function(123)) 
    except TypeError as e:
        print(e) 
        