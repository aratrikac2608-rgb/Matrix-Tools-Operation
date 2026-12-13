import numpy as np

def inp_mat(prompt):
    print(prompt)
    rows = int(input("Enter the number of rows: "))
    cols = int(input("Enter the number of cols: "))

    print("Enter the value of matrix row by row: ")
    matrix = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        
        if len(row) != cols:
            print("Enter exactly",cols,"elements")
            return None
        
        matrix.append(row)
        
    return np.array(matrix)

def Operations():
    while True:
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Trasnpose")
        print("6. Determinant")
        print("7. Exit")

        choice = input("Enter the choice(1-7): ")        
        if choice == "7":
            break

        mat1 = inp_mat("Matrix 1: ")

        if choice == "5":
            print("Result: \n",np.transpose(mat1))
            continue
        
        elif choice == "6":
            if mat1.shape[0] == mat1.shape[1]:
                print("Determinant:", np.linalg.det(mat1))
            else:
                print("Determinant is possible only for square matrices.")
            continue
        
        else:
            mat2 = inp_mat("Matrix 2: ")

        if choice == "1":
            if mat1.shape == mat2.shape:
               print("Result: \n", mat1 + mat2)
            else:
                print("Matrices must be of same dimension.")

        elif choice == "2":
            if mat1.shape == mat2.shape:
                print("Result: \n", mat1 - mat2)
            else:
                print("Matrices must be of same dimension.")  

        elif choice == "3":
            if mat1.shape[1] == mat2.shape[0]:
                print("Result:\n", np.dot(mat1, mat2))
            else:
                print("Multiplication not possible.")

        elif choice == "4":
            if mat1.shape == mat2.shape:
                if np.any(mat2 == 0):
                    print("Division by zero is not possible.")
                else:
                    print("Result:\n", np.divide(mat1, mat2))


        else:
            print("Invalid")  

Operations()          