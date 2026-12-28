# num = [10,20,30,40,50]# 1 million
# num2  = []
# for i in num:
#     num2.append(i*2)
# print(num2)


# Numpy
import numpy as np
# num3 = np.array([10,20,30,40,50])
# result = num3 + 2
# result1 = num3 * 2
# result2 = num3 - 2
# print(result)
# print(result1)
# print(result2)


arr1 = np.array([10,20,30.4,40,50]) # 1-Dimensional Array
arr2 = np.array([[10,20,30],[40,50,60]]) # 2-Dimensional Array
arr3 = np.array([[[10,20,30],[40,50,60]],[[70,80,90],[100,110,120]]]) 

# print(arr1.size)
# print(arr3.dtype)
# demo = arr3.astype(float)
# print(demo.dtype)

# print(arr1.size)
# print(arr2.size)
# print(arr3.size)

# print(arr1.ndim)
# print(arr2.ndim)
# print(arr3.ndim)

# arr5 =np.zeros((5,6))
# print(arr5)

# arr6 = np.ones((2,3))
# print(arr6)

# arr7 = np.full((3,4), 5)
# print(arr7)


# arr8 =np.arange(1,11,2)
# print(arr8)

# arr9 = np.eye(3)
# print(arr9)



#  agrregate functions
# arr10 =np.array([10,20,30,40,50,60,70,80,90,100])
# result = np.mean(arr10)
# result1 = np.median(arr10)
# result2 = np.std(arr10)
# result3 = np.var(arr10)
# result4 = np.sum(arr10)
# result5 = np.min(arr10)
# result6 = np.max(arr10)
# print(result)
# print(result1)
# print(result2)
# print(result3)
# print(result4)
# print(result5)
# print(result6)


# indexing and slicing
arr11 = np.array([10,20,30,40,50,60,70,80,90,100])
# print(arr11[3:6])

# Fancy indexing
# print(arr11[[2,5,8]])

# # filtering\ boolean masking
# print(arr11[arr11>50])

# reshaping 

# arr12 = np.array([[10,20,30],[40,50,60]])
# print(arr12)
# print(arr12.reshape(2,3))   # it creates a new array with the specified shape without changing the original array

# flattening
# arr13 = np.array([[10,20,30],[40,50,60]])
# arr14 = arr13.flatten() #(copy) it creates a copy of the original array and returns a 1-D array
# arr15 = arr13.ravel() # (view) it returns a flattened 1-D array and does not create a copy of the original array
# print(arr14)
# print(arr15)

prices = [1000,2000,3000,4000,5000]
discounted_prices = []

for price in prices:
    discount_amount = price * 0.9
    discounted_prices.append(discount_amount)
print(discounted_prices)


