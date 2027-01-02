# num = [10,20,30,40,50]
# num2 = []
# for i in num:
#  num2.append(i**2)
#  print(num2)
#import numpy as np
#array1 = np.array([10, 20, 30, 40])
#result = array1*2
#print(result)

# import numpy as np
# array1 = np.array([10, 20, 30, 40])
# result = array1 * 2
# result2 = array1 + 5
# print(result)
# print(result2)
# import numpy as np
# array1= np.array([10, 20, 30, 40])
# array1=np.zeros((3,4))
# array1=np.ndim(array1)
# array1=np.size(array1)
# array1=np.shape(array1)
# array1=np.dtype(array1)]
# print(array1)
mobile_prices = [1000, 2000, 3000, 4000]
discounted_mobile_prices = []
for price in mobile_prices:
    discount = price-(price * 10 / 100)
    discounted_mobile_prices.append(discount)
print(discounted_mobile_prices)