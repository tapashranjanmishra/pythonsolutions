def sum_of_matrices(matrix1, matrix2):
    """
    Calculate the sum of two matrices.
    
    Args:
        matrix1: First matrix (list of lists)
        matrix2: Second matrix (list of lists)
    
    Returns:
        Sum of the two matrices (list of lists)
    """
    if len(matrix1) != len(matrix2) or len(matrix1[0]) != len(matrix2[0]):
        raise ValueError("Matrices must have the same dimensions")
    
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] + matrix2[i][j])
        result.append(row)
    
    return result


def print_matrix(matrix):
    """Print matrix in a readable format."""
    for row in matrix:
        print([f"{val:6.2f}" if isinstance(val, float) else f"{val:6}" for val in row])

matrix_a = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

matrix_b = [
    [9, 8, 7],
    [6, 5, 4],
    [3, 2, 1]
]

print("Matrix A:")
print_matrix(matrix_a)
print("\nMatrix B:")
print_matrix(matrix_b)

result = sum_of_matrices(matrix_a, matrix_b)
print("\nSum (A + B):")
print_matrix(result)