"""
Gauss-Jordan Elimination Project Scaffold

Name(s): James L., Hudson M., Xavier B., Nora P.
Date: 12/2/2026

Complete the functions below to implement the
Gauss-Jordan elimination algorithm.

Matrices are represented as lists of lists.

Example:

A = [
    [1, 2, 3],
    [2, 1, 4],
    [3, 2, 1]
]
"""

def print_matrix(A):                                          # Coded by James L.
    for row in A:
        newRow = []                                           # Creating blank table to hold A's values named newRow
        for val in row:
            newRow.append(val)                                # Each value found in A is added to variable newRow
        print(newRow)                                         # Prints all values after finishing sorting
    print("")                                                 # Creates line skip to seperate tables

def swap_rows(A, r1, r2):                                      # Coded by James L.
    holder1 = A[r1]                                           # Place holder table to hold the row at r1
    holder2 = A[r2]                                           # Place holder table to hold the row at r2

    A[r1] = holder2                                           # Swaps row at r1 with row at r2
    A[r2] = holder1                                           # Swaps row at r2 with row at r1

def scale_row(A, row, scalar):                                # Coded by James L.
    if scalar != 0 or None:                                   # Checks if scalar is = 0 or if a value was provided at all, if not the function will continue
        for i in range(len(A[row])):                          # For every value in row of A, it will repeat
            A[row][i] = A[row][i] * scalar                    # Multiplies a value in A by the scalar
    else:                                                     # If scalar is = 0 or None, will respond with a error message and not scale the row
        print("Error in scale_row: Scalar cannot be 0")

def add_multiple_row(A, source, target, scalar):              # Coded by James L.
    for i in range(len(A[target])):                           # For every value in target of A, it will repeat
        A[target][i] = A[target][i] + (A[source][i] * scalar) # Multiplies the value of A[source] by the scalar, and then adds it to the respective value of A[target]
    
def find_pivot_row(A, start_row, column):                     # Coded by James L.             
    for i in range(start_row, len(A)):                        # Will go through every row in A starting at the row at start_row
        if abs(A[i][column]) > 0:                             # Searching for a value over 0 in the specified column
            return i                                          # Found value > 0, returns row number
        return None                                           # If no value > 0 is found, will return None
  
def gauss_jordan(A):
    """
    Convert matrix A to Reduced Row-Echelon Form (RREF).

    Requirements:
        - Use row swaps when necessary
        - Scale pivot rows
        - Eliminate above and below pivots
        - Print each operation performed
        - Detect singular matrices

    Return:
        True  if successful
        False if matrix is singular
    """

    n = len(A)

    # TODO: Implement the Gauss-Jordan algorithm

    return True


def is_identity(A):
    """
    Return True if A is the identity matrix.

    Otherwise return False.
    """

    n = len(A)

    # TODO: Implement this function
   


# --------------------------------------------------
# Test Cases
# --------------------------------------------------

def main():

    print("Test 1: Identity Matrix")
    A1 = [
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]
    ]

    print_matrix(A1)

    print("Test 2: General Matrix")
    A2 = [
        [1, 2, 3],
        [2, 1, 4],
        [3, 2, 1]
    ]

    print_matrix(A2)

    print("Test 3: Matrix Requiring Row Swap")
    A3 = [
        [0, 2, 1],
        [1, 3, 4],
        [2, 1, 5]
    ]

    print_matrix(A3)

    print("Test 4: Singular Matrix")
    A4 = [
        [1, 2, 3],
        [2, 4, 6],
        [3, 6, 9]
    ]

    print_matrix(A4)

    # Uncomment these once gauss_jordan() works

    # gauss_jordan(A1)
    # gauss_jordan(A2)
    # gauss_jordan(A3)
    # gauss_jordan(A4)


if __name__ == "__main__":
    main()
