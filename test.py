import numpy as np

for i in range(4):
    print(i)  

arr = np.zeros((5,5), dtype = int)
print(arr)
k = 4
rows, column = arr.shape
for row in range(rows):
    for col in range(column):
        if row + k <= rows and column > col - k + 1 >= 0:
            for i in range(k):
                arr[row + i, col - i] = 1

print(arr)
print(np.any(arr == 0))

