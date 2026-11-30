"""
Gauss-Jordan Elimination Project Scaffold

Name(s):
Date:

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


def print_matrix(A):
    """
    Print a matrix in a readable format.
    """

    for row in A:
        print(row)

    print()


def swap_rows(A, r1, r2):
    """
    Swap rows r1 and r2 in matrix A.

    Example:
        swap_rows(A, 0, 2)
    """

    # TODO: Implement this function
   


def scale_row(A, row, scalar):
    """
    Multiply every element in a row by scalar.

    Example:
        scale_row(A, 1, 3)

    Note:
        Scalar should not be zero.
    """

    # TODO: Implement this function
   


def add_multiple_row(A, source, target, scalar):
    """
    Add a multiple of one row to another row.

    target_row = target_row + scalar * source_row

    Example:
        add_multiple_row(A, 0, 2, -3)

    This corresponds to:

        R3 <- R3 - 3R1
    """

    # TODO: Implement this function
    


def find_pivot_row(A, start_row, column):
    """
    Return the index of a row containing a non-zero
    pivot in the specified column.

    Return None if no pivot exists.

    Example:
        row = find_pivot_row(A, 1, 1)
    """

    # TODO: Implement this function
  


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