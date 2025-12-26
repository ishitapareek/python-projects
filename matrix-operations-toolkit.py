from numpy import *

def multiply_matrices(mat1, mat2):
    
    result = []
    rows_mat1 = len(mat1)
    cols_mat1 = len(mat1[0])
    rows_mat2 = len(mat2)
    cols_mat2 = len(mat2[0])

    # Initialize result matrix with zeros
    for i in range(rows_mat1):
        result.append([0] * cols_mat2)

    # Perform multiplication
    for i in range(rows_mat1):
        for j in range(cols_mat2):
            for k in range(cols_mat1):
                result[i][j] += mat1[i][k] * mat2[k][j]
    
    return array(result)


def input_matrix(size):

    m = []
    for i in range(size):
        m.append([])
        for j in range(size):
            c = int(input(f"Enter the value for element ({i + 1}, {j + 1}): "))
            m[i].append(c)


    matrix = array(m)

    print('Matrix: \n', matrix)
    
    return matrix


def getSubMatrix(elementIndex, matrix):

    subMatrix = []
    
    for rowIndex in range(1, len(matrix)):
        
        row = []
        
        for colIndex in range(0, len(matrix)):            
            if colIndex != elementIndex:
                row.append(matrix[rowIndex][colIndex])

        subMatrix.append(row)
                          

    return subMatrix


#Recusive method to calculate determinant of N x N matrix

def calculateDeterminant(matrix):

    #for 2 x 2 matrix, end recursion and calculate determinant and return it
    if len(matrix) == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]

    determinant = 0
    
    for colIndex in range(len(matrix)): #loop through each column
        element = matrix[0][colIndex]
        
        multiplyFactor = 0

        if colIndex % 2 == 0:
            multiplyFactor = 1
        else:
            multiplyFactor = -1

        #determine the submatrix of the selected element
        subMatrix = getSubMatrix(colIndex, matrix)
        
        #make a recursive call by passing the subMatrix
        determinant += element * calculateDeterminant(subMatrix) * multiplyFactor

    return determinant


#MAIN CODE

matrix1_size = int(input('Enter square matrix 1 size: '))
matrix2_size = int(input('Enter square matrix 2 size: '))


print('\nEnter for Matrix 1: \n')
matrix1 = input_matrix(matrix1_size)

print('\nEnter for Matrix 2: \n')
matrix2 = input_matrix(matrix2_size)

determinant1 = calculateDeterminant(matrix1)
determinant2 = calculateDeterminant(matrix2)

print('\ndet(Matrix 1) = ', determinant1)
print('det(Matrix 2) = ', determinant2)

print('det(Matrix 1) x det(Matrix 2) = ', determinant1 * determinant2)


matricesProduct = False
determinant1x2 = False
    

if matrix1_size == matrix2_size:

    matricesProduct = multiply_matrices(matrix1, matrix2)
    print('\nMatrix 1 x Matrix 2 = ',)
    print(matricesProduct)

    determinant1x2 = calculateDeterminant(matricesProduct)
    print('\ndet(Matrix 1 x Matrix 2) = ', determinant1x2, '\n')

#to verify det(AB) = det(A) x det(B)

if matrix1_size != matrix2_size:
    print('Matrix property: det(AB) = det(A) x det(B) is not verified since matrices could not be multiplied')
    
else:
    if determinant1x2 == determinant1 * determinant2:
        print('Matrix property: det(AB) = det(A) x det(B) is verified')
    else:
        print('Matrix property: det(AB) = det(A) x det(B) is not verified')
