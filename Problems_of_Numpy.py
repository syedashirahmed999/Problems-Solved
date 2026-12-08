
from operator import inv

import numpy as np
import pandas as pd

print("Numpy and Pandas Problem")

zeros = np.zeros(5)
ones = np.ones(5)
print("Zeros:", zeros)
print("Ones:", ones)

# -------------------------------------

arr = np.arange(10)

print(arr[::-1])

# ---------------------------------------

array = np.arange(1,17).reshape(4,4)
first_row = array[0]
last_row = array[-1]
print(first_row)
print(last_row)

# --------------------------------

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(np.hstack((a,b)))

# ----------------------------------

array = np.arange(10)
array[array % 2 == 0] = -1
print(array)

# --------------------

arr = np.array([1, 0, 2, 0, 3, 0, 4])

non_zero = np.nonzero(arr)
print(non_zero)

# ------------------------

# Exercise 25: Extract numbers from an array
# Write a code to extract all numbers from an array that are between 5 and 10 (inclusive).

# Given:

arr = np.arange(15)
# Expected Output:
# [ 5  6  7  8  9 10]

result = arr[(arr >= 5) & (arr <= 10)]
print(result)

# Exercise 26: Create a random 3×2 matrix and find its maximum and minimum values
# Expected Output (can vary):

# [[0.9 0.05]
#  [0.7 0.2]
#  [0.4 0.6]]
# Max Value: 0.9
# Min Value: 0.05

matrix = np.random.randint(12,38, size=(3,2))
max = matrix.max()
min = matrix.min()
print(matrix)
print(max)
print(min)

# Exercise 27: Sorting a NumPy array based on a specific column
# Given:
sampleArray = np.array([[34, 43, 73], [82, 22, 12], [53, 94, 66]])
# Expected Output:
# Original array:
# [[34 43 73]
#  [82 22 12]
#  [53 94 66]]
# Sorted array:
# [[82 22 12]
#  [34 43 73]
#  [53 94 66]]

sorted_indices = sampleArray[:, 1].argsort()

sorted_array = sampleArray[sorted_indices]

print(sorted_array)

# Exercise 18: Find the common items between two arrays
# Given:

a = np.array([1, 2, 3, 2, 8, 4, 2, 4])
b = np.array([2, 4, 5, 6, 8])

# Expected Output:
# [2 4 8]

print(np.intersect1d(a,b))

# Exercise 19: Perform arithmetic operations on two NumPy arrays element-wise
# Add two NumPy arrays element by element.
# Multiply two NumPy arrays element by element.
# Given:

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
             
# Expected Output:
# Element-wise Sum: [5 7 9]
# Element-wise multiplication: [ 4 10 18]

print(a + b)
print(a * b)

# Exercise 20: Matrix multiplication
# Write a code to compute the dot product of two NumPy arrays

# Given:

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Expected Output:
# Dot Product: 32

print(a @ b) 
# or
print(np.dot(a,b))

# Exercise 21: Compute the mean, median, and standard deviation of a NumPy array
# Mean: Average of numbers.
# Median: Middle value when sorted.
# Standard Deviation: How spread out values are from the mean.
# Given:

arr = np.array([10, 20, 30, 100, 200, 300])

# Expected Output:
# Mean: 110.0
# Median: 65.0
# Standard Deviation: 107.08252269472673

print(np.mean(arr))
print(np.median(arr))
print(np.std(arr))

# Exercise 28: Delete and Insert a Column in a NumPy Array
# Delete the second column from a given array and insert the following new column in its place.

# Given:

sampleArray = np.array([[34,43,73],[82,22,12],[53,94,66]])
newColumnToAdd = np.array([10, 10, 10])

# Expected Output:
# [[34 10 73]
#  [82 10 12]
#  [53 10 66]]

sampleArray = np.delete(sampleArray,1, axis=1)
sampleArray = np.insert(sampleArray,1,newColumnToAdd, axis=1)

print(sampleArray)

# Exercise 29: Swap column 1 and 2 in a 2D array
# Given:

arr = np.arange(9).reshape(3, 3)
# # The columns are at index 0, 1, 2. We want to rearrange to 0, 2, 1
# Expected Output:

# Before
# [[0 1 2]
#  [3 4 5]
#  [6 7 8]]

# After
# [[0 2 1]
#  [3 5 4]
#  [6 8 7]]

arr[:, [1,2]] = arr[:, [2,1]]

print(arr)

arr[:, [0,2]] = arr[:, [2,0]]

print(arr)

# Exercise 31: Create a 3×3 array of random integers and sort it row-wise

random = np.random.randint(20,100, size=(3,3))
sorted_array = np.sort(random, axis=1)
print(sorted_array)

# Exercise 32: Shuffle an array randomly
# Given:

arr = np.arange(10)
# Expected Output (can vary):
# Original Array: [0 1 2 3 4 5 6 7 8 9]
# Shuffled Array: [4 8 6 1 2 3 5 7 9 0]

np.random.shuffle(arr)
print(arr)

# Exercise 33: Create a 5×5 2D array with 1s on the border and 0s inside.
# Expected Output:

# [[1. 1. 1. 1. 1.]
#  [1. 0. 0. 0. 1.]
#  [1. 0. 0. 0. 1.]
#  [1. 0. 0. 0. 1.]
#  [1. 1. 1. 1. 1.]]

arr = np.ones((5,5))
arr[1:-1, 1:-1] = 0
print(arr)

# extra
arr = np.zeros((10,10))

arr[1:-1, 1:-1] = 1
print(arr)

# Exercise 35: Sort the rows of a 2D array based on the values of the second column
# Given:
arr = np.array([[8, 4, 1],
                 [5, 2, 7],
                 [6, 9, 3]])

# Expected Output:
# [[5 2 7]
#  [8 4 1]
#  [6 9 3]]

arr[[0,1], :] = arr[[1,0], :]
print(arr)

# more
arr[[2,0], :] = arr[[0,2], :]
print(arr)

# Exercise 36: Flatten a multi-dimensional NumPy array
# Write a code to Convert a 2D array into a 1D array.

# Given:
arr = np.array([[1, 2], [3, 4], [5, 6]])
# Expected Output:
# Original Array:
#  [[1 2]
#  [3 4]
#  [5 6]]
# Flattened Array: [1 2 3 4 5 6]

new_shape = arr.flatten()
print(new_shape)

# Exercise 37: Stack two arrays vertically and horizontally
# Given:

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Expected Output:
# Vertical Stack:
#  [[1 2 3]
#  [4 5 6]]
# Horizontal Stack:
#  [1 2 3 4 5 6]

horizontally = np.hstack((a,b))  # hsatck is horizaontal stack used to stack horizontal arrays
print(horizontally)

vertically = np.vstack((a,b))  # vstack is vertical stack used to stack vertially arrays
print(vertically)   

# Exercise 38: Split an array into 3 equal parts
# Split a 1D array of 9 elements into 3 equal parts.

# Given:
arr = np.arange(9)

# Expected Output:
# Original Array: [0 1 2 3 4 5 6 7 8]
# Split Arrays: [array([0, 1, 2]), array([3, 4, 5]), array([6, 7, 8])]

splitting = np.hsplit(arr, 3)  # hsplit is horizontal split
print(splitting)


# Exercise 39: Perform Addition and Squaring on Arrays
# Given

arrayOne = np.array([[5, 6, 9],[21, 18, 27]])
arrayTwo = np.array([[15, 33, 24], [4, 7, 1]])

# Expected Output:

# Result of array addition:
# [[20 39 33]
#  [25 25 28]]

# Result with each element squared:
# [[ 400 1521 1089]
#  [ 625  625  784]]

result_add = arrayOne + arrayTwo
print(result_add)

result_mul = np.square(result_add)
print(result_mul)

# Exercise 40: Invert a matrix
# Given:
arr = np.array([[1, 2], [3, 4]])

# Expected Output:
# [[-2.   1. ]
#  [ 1.5 -0.5]]

inverse = np.linalg.inv(arr)
print(inverse)


# Exercise 41: Use boolean indexing to filter values less than a given number
# From an array, return values less than 30.

# Given:
arr = np.array([5, 12, 29, 30, 44, 7, 18])
# Expected Output:

# Values < 30: [ 5 12 29  7 18]

arr = arr[arr < 30]
print(arr)

# Exercise 42: Count the number of occurrences of each unique element
# Given:

arr = np.array([2, 3, 2, 5, 3, 3, 2, 5, 2])

# Expected Output:
# Value 2 occurs 3 time(s)
# Value 3 occurs 3 time(s)
# Value 5 occurs 2 time(s)

value, count = np.unique(arr,return_counts=True)
for v,c in zip(value,count):
    print(f"Value: {v} occurs {c} times")


# Exercise 43: Find the intersection and union of two arrays
# Intersection: elements present in both arrays.
# Union: all unique elements from both arrays, sorted.
# Given:

a = np.array([1, 2, 3, 5, 7])
b = np.array([3, 4, 5, 6, 7])
# Expected Output:

# Intersection: [3 5 7]
# Union: [1 2 3 4 5 6 7]

intersection = np.intersect1d(a,b)
print(intersection)

union = np.union1d(a,b)
print(union)

# Exercise 44: Transpose a matrix
# Transposing a matrix means flipping it over its diagonal.

# Given:
arr = np.array([[1, 2], [3, 4]])
# Expected Output:

# [[1 3]
#  [2 4]]

transpose = np.linalg.matrix_transpose(arr)
print(transpose)


