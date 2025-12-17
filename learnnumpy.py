# ====== for multy dimentional array we use numpy =======
import numpy as np
from numpy import *

# print(np.__version__)
# arr = array([23,45,45,4.4,56])
# print(arr.dtype)

# ====== linspace =======

# lp = linspace(1,20,10)
# print(lp)

# ====== arrange ========

# arr = arange(1,20,3)
# print(arr)

# ======= add 5 into all element ======

# arr = array([1,4,3,5,6])
# print(arr+5)

# ======= add 2 array ======= 

# arr1 = array([1,4,3,5,6])
# arr2 = array([1,3,4,6,7])

# print(arr1+arr2)

# ======= shallow copy =======

# arr1 = array([12,3,4,6,7])
# arr2 = arr1.view()

# arr1[1] = 9

# print(id(arr1))
# print(id(arr2))

# ====== multi dimentional array ==========

arr1 = array([
                [12,3,4,6,5,6],
                [23,5,67,6,7,3]
        ])

print(arr1)
