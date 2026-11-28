import numpy as np

n = int(input("Enter the number of elements: "))
numbers = list(map(int, input("Enter the elements separated by space: ").split()))[:n]
arr = np.array(numbers)
print("Array:", arr)
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean:", np.mean(arr))
print("Elements at odd indices:", arr[1::2])
print("Array after adding 5 to every element:", arr + 5)
print("Mean (two decimal places):", format(np.mean(arr), ".2f"))
