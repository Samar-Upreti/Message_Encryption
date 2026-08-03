import numpy as np

def data():
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    arr = []

    for i in range(rows):
        row = []
        for j in range(cols):
            value = int(input(f"Enter value for R{i+1} C{j+1}: "))
            row.append(value)
        arr.append(row)

    arr = np.array(arr)

    print("\nNumPy Array:")
    print(arr)

if __name__ == "__main__":
    data()