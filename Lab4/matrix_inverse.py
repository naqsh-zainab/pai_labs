
import numpy as np

def recursive_inverse(array, row=0, col=0):
    if row == array.shape[0]:
        return array

    if col == array.shape[1]:
        return recursive_inverse(array, row + 1, 0)

    if array[row, col] != 0:
        array[row, col] = 1 / array[row, col]

    return recursive_inverse(array, row, col + 1)


original_array = np.array([
    [2, 4, 5],
    [3, 6, 8],
    [10, 12, 15]
], dtype=float)

print("Original Array:")
print(original_array)

print("Recursive Inverse:")
print(recursive_inverse(original_array.copy()))
