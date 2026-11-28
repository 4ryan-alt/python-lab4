import numpy as np

numbers = list(map(float, input("Enter numbers separated by space: ").split()))
arr = np.array(numbers)
total = np.sum(arr)
average = np.mean(arr)
maximum = np.max(arr)
above = arr[arr > average]
print("Array:", arr)
print("Sum:", total)
print("Average:", average)
print("Maximum:", maximum)
print("Elements greater than average:", above)
print("Total of elements greater than average:", np.sum(above))
print("Count of elements greater than average:", len(above))
