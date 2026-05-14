# 123.py
# This file demonstrates a NumPy array and a basic NumPy operation.
# NumPy is a popular library for numerical computing in Python.
# A NumPy array is a multi-dimensional container for numbers.
# Example:
#   import numpy as np
#   a = np.array([1, 2, 3])
#   print(np.square(a))  # [1 4 9]

import numpy as np

array = np.array([[1,2,3,4],
                   [5,6,7,8],
                   [9,10,11,12],
                   [13,14,15,16]])

# Array indexing examples:
# print(array[0,0])  # first row, first column
# print(array[0:1])
# print(array[:,0:2])
# print(array[0])
print(np.square(array))
