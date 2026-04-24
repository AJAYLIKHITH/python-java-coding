# Taking matrix dimensions
ar = int(input("Enter the number of rows of arr1: "))
ac = int(input("Enter the number of cols of arr1: "))
br = int(input("Enter the number of rows of arr2: "))
bc = int(input("Enter the number of cols of arr2: "))

# Input first matrix
mat1 = []
print("Enter elements of first matrix:")
for i in range(ar):
    row = []
    for j in range(ac):
        a = int(input(f"mat1[{i}][{j}] = "))
        row.append(a)
    mat1.append(row)

# Input second matrix
mat2 = []
print("Enter elements of second matrix:")
for i in range(br):
    row = []
    for j in range(bc):
        a = int(input(f"mat2[{i}][{j}] = "))
        row.append(a)
    mat2.append(row)

# Check compatibility
if ac != br:
    print("Matrix multiplication not possible (ac != br)")
else:
    # Initialize result matrix with zeros
    mul = [[0 for _ in range(bc)] for _ in range(ar)]

    # Perform multiplication
    for i in range(ar):
        for j in range(bc):
            for k in range(ac):  # or br
                mul[i][j] += mat1[i][k] * mat2[k][j]

    # Print result
    print("Resultant Matrix:")
    for row in mul:
        print(row)
