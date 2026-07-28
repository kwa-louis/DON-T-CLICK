def read_matrix(rows, cols, label=""):
    print(f"Enter the {rows}x{cols} matrix {label} row by row:")
    matrix = []
    for r in range(rows):
        while True:
            row_input = input(f"Enter row {r + 1}: ").split()
            if len(row_input) != cols:
                print(f"Error: Expected {cols} values, got {len(row_input)}. Try again.")
                continue
            row = []
            for value in row_input:
                row.append(float(value))
            matrix.append(row)
            break
    return matrix


def print_matrix(matrix):
    for row in matrix:
        line = ""
        for value in row:
            line = line + f"{value:g}  "
        print(line.strip())
    print()


def transpose_matrix(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    transposed = []
    for c in range(cols):
        new_row = []
        for r in range(rows):
            new_row.append(matrix[r][c])
        transposed.append(new_row)
    return transposed


def add_matrices(matrix_a, matrix_b):
    rows = len(matrix_a)
    cols = len(matrix_a[0])
    result = []
    for r in range(rows):
        new_row = []
        for c in range(cols):
            new_row.append(matrix_a[r][c] + matrix_b[r][c])
        result.append(new_row)
    return result


def multiply_matrices(matrix_a, matrix_b):
    rows_a = len(matrix_a)
    cols_a = len(matrix_a[0])
    cols_b = len(matrix_b[0])
    result = []
    for r in range(rows_a):
        new_row = []
        for c in range(cols_b):
            cell_sum = 0
            for k in range(cols_a):
                cell_sum += matrix_a[r][k] * matrix_b[k][c]
            new_row.append(cell_sum)
        result.append(new_row)
    return result


print("Part A — Transpose")
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
matrix = read_matrix(rows, cols)
print("\nOriginal Matrix:")
print_matrix(matrix)
print("Transposed Matrix:")
print_matrix(transpose_matrix(matrix))

print("Part B — Addition")
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))
matrix_a = read_matrix(rows, cols, "A")
matrix_b = read_matrix(rows, cols, "B")
print("\nMatrix A + Matrix B:")
print_matrix(add_matrices(matrix_a, matrix_b))

print("Part C — Multiplication")
rows_a = int(input("Enter number of rows for Matrix A: "))
cols_a = int(input("Enter number of columns for Matrix A: "))
matrix_a = read_matrix(rows_a, cols_a, "A")
rows_b = cols_a
print(f"Matrix B must have {rows_b} rows (to match columns of A).")
cols_b = int(input("Enter number of columns for Matrix B: "))
matrix_b = read_matrix(rows_b, cols_b, "B")
print("\nMatrix A x Matrix B:")
print_matrix(multiply_matrices(matrix_a, matrix_b))
