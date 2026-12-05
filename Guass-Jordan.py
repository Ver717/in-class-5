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
            if isinstance(val, float):                        # If the value found is a decimal, it will round up to the closest tenth
                newRow.append(round(val, 1))
            else:                                             # If the value found is not a decimal, the whole number will be added
                newRow.append(val)                            # Each value found in A is added to variable newRow
        print(newRow)                                         # Prints all values after finishing sorting
    print("")                                                 # Creates line skip to seperate tables

def swap_rows(A, r1, r2):                                     # Coded by James L.
    holder1 = A[r1]                                           # Place holder table to hold the row at r1
    holder2 = A[r2]                                           # Place holder table to hold the row at r2

    A[r1] = holder2                                           # Swaps row at r1 with row at r2
    A[r2] = holder1                                           # Swaps row at r2 with row at r1

def scale_row(A, row, scalar):                                # Coded by James L.
    if scalar != 0 and scalar is not None:                    # Checks if scalar is = 0 or if a value was provided at all, if not the function will continue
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
    return None                                               # If no value > 0 is found, will return None
  
def gauss_jordan(A):                                          # Coded by Hudson M.
    FLOATFIX = 1e-9
    n = len(A)

    for col in range(n):
        #find a row with a nonzero entry in this column
        pivot_row = find_pivot_row(A, col, col)

        #if no pivot available --> column has no pivot --> matrix is singular
        if pivot_row is None:
            return False

        #swap the pivot row up to the diagonal if needed
        if pivot_row != col:
            swap_rows(A, col, pivot_row)
            print_matrix(A)

        #scale the pivot row so the pivot becomes 1
        pivot = A[col][col]
        if pivot != 1:
            scale_row(A, col, 1 / pivot)
            A[col][col] = 1                                   
            for j in range(len(A[col])):        
                if abs(A[col][j]) < FLOATFIX:
                    A[col][j] = 0
            print_matrix(A)

        #eliminate this column in every other row (above AND below)
        for r in range(n):
            if r == col:
                continue
            factor = A[r][col]
            if abs(factor) > FLOATFIX:
                add_multiple_row(A, col, r, -factor)
                for j in range(len(A[r])):
                    if abs(A[r][j]) < FLOATFIX:
                        A[r][j] = 0
                print_matrix(A)

    return True

#Nora
def is_identity(A):
    """
    Return True if A is the identity matrix.

    Otherwise return False.
    """
    
    n = len(A)
    if n == 0: #check for matrix of size 0, can't be identity
        return False

    for r in range(n):
        if len(A[r]) != n: #matrix is not square, cant be identity
            return False
        
        for c in range(n):
            expected = 1 if r == c else 0 #evaluates to one if on diagonal
            if A[r][c] != expected:
                return False

    return True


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
    print(str(is_identity(A1)) + "\n")
    print("-------------------------------")

    print("Test 2: General Matrix")
    A2 = [
        [1, 2, 3],
        [2, 1, 4],
        [3, 2, 1]
    ]
    print("Matrix before Gauss-Jordan:")
    print_matrix(A2)
    print("After Gauss-Jordan")
    success2 = gauss_jordan(A2)
    print("Gauss-Jordan Success:", success2)
    print("Final Reduced Row Echelon Form:")
    print_matrix(A2)
    print("Is Identity:", is_identity(A2))
    print("-------------------------------")

    print("Test 3: Matrix Requiring Row Swap")
    A3 = [
        [0, 2, 1],
        [1, 3, 4],
        [2, 1, 5]
    ]
    print("Matrix before Gauss-Jordan:")
    print_matrix(A3)
    print("After Gauss-Jordan")
    success3 = gauss_jordan(A3)
    print("Gauss-Jordan Success:", success3)
    print("Final Reduced Row Echelon Form:")
    print_matrix(A3)
    print("Is Identity:", is_identity(A3))
    print("-------------------------------")

    print("Test 4: Singular Matrix")
    A4 = [
        [1, 2, 3],
        [2, 4, 6],
        [3, 6, 9]
    ]
    print("Matrix before Gauss-Jordan:")
    print_matrix(A4)
    print("After Gauss-Jordan")
    success4 = gauss_jordan(A4)
    print("Gauss-Jordan Success:", success4)
    print("Final Reduced Row Echelon Form:")
    print_matrix(A4)
    print("Is Identity:", is_identity(A4))
    print("-------------------------------")


if __name__ == "__main__":
    main()
