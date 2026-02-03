import numpy as np

def input_matrix(name):
    print(f"\nEnter details for Matrix {name}:")
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    print(f"Enter elements row-wise for Matrix {name}:")
    elements = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        elements.append(row)

    return np.array(elements)

def display_matrix(matrix, name="Result"):
    print(f"\n{name}:")
    print(matrix)

def matrix_operations():
    print("\n===== MATRIX OPERATIONS TOOL =====")

    A = input_matrix("A")
    B = input_matrix("B")

    while True:
        print("\nChoose Operation:")
        print("1. Addition (A + B)")
        print("2. Subtraction (A - B)")
        print("3. Multiplication (A × B)")
        print("4. Transpose of A")
        print("5. Determinant of A")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        try:
            if choice == '1':
                result = A + B
                display_matrix(result, "A + B")

            elif choice == '2':
                result = A - B
                display_matrix(result, "A - B")

            elif choice == '3':
                result = np.dot(A, B)
                display_matrix(result, "A × B")

            elif choice == '4':
                result = A.T
                display_matrix(result, "Transpose of A")

            elif choice == '5':
                if A.shape[0] == A.shape[1]:
                    det = np.linalg.det(A)
                    print(f"\nDeterminant of A: {det:.2f}")
                else:
                    print("\nDeterminant is only defined for square matrices.")

            elif choice == '6':
                print("\nExiting Matrix Operations Tool. Goodbye!")
                break

            else:
                print("\nInvalid choice. Please select 1-6.")

        except ValueError as e:
            print("\nError:", e)
        except Exception as e:
            print("\nOperation failed:", e)

if __name__ == "__main__":
    matrix_operations()
