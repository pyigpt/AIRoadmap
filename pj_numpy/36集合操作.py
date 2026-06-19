import numpy as np
arr1=np.array((1,1,2,2,2,3,4,5,4,4,5,7))
print(np.unique(arr1))#去掉重复的，改成集合
arr2=np.array((1,2,3,4))
arr3=np.array((3,4,5,6))
print(np.union1d(arr2,arr3))#并集
print(np.intersect1d(arr2,arr3,assume_unique=True))#交集
print(np.setdiff1d(arr2,arr3,assume_unique=True))#差集
print(np.setxor1d(arr2,arr3,assume_unique=True))#对称差
