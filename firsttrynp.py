#Education.py #class definitions


#main.py
##import Education as ed
#s1 = ed.Student()

import numpy as np

grades = np.array([85,90,78,95])
print(grades)

matrix = np.array([[1,2],[3,4]])
print(matrix)

print(grades.size)
print(grades.dtype)

print(matrix.shape) # (2,2) : rows and columns
print(matrix.ndim) # 2: number of dimensions
print(matrix.size) # 4: total elements
print(matrix.dtype) # Data type of elements

print(np.mean(grades)) #average
print(np.median(grades)) #middle value
print(np.min(grades)) #lowest grade
print(np.max(grades)) #highest grade
print(grades.sum()) #total
print(grades.std()) #population standard deviation

print(grades[grades >= 90]) #[90,95]
print(np.sum(grades >= 80)) # 3: count grades at least 80
result = np.where(grades >= 80, "Pass", "Fail")
print(result)