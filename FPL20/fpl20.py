import numpy as np

numbers = list(map(float, input("Enter numbers separated by space: ").split()))
arr = np.array(numbers)
mean = np.mean(arr)
variance = np.var(arr)
std_dev = np.std(arr)
limit = mean + std_dev
above = arr[arr > limit]
print("Array:", arr)
print("Mean:", mean)
print("Variance:", variance)
print("Standard Deviation:", std_dev)
print("Mean + Standard Deviation:", limit)
print("Elements greater than mean + standard deviation:", list(above))
