import numpy as np
arr1=np.array([1,2,3,4,5])
arr2=np.array([11,22,33,44,55])
print(np.add(arr1,arr2))#加法
print(np.subtract(arr2,arr1))#减法
print(np.multiply(arr1,arr2))#乘法
print(np.divide(arr2,arr1))#除法
print(np.power(arr2,arr1))#幂积
print(np.mod(arr2,arr1),np.remainder(arr2,arr1))#求余数
print(np.divmod(arr2,arr1))#返回商和余数
print(np.absolute(arr1+arr2))#返回绝对值
#四舍五入
arr3=np.array([-3.1415916,3.1415926])
print(np.trunc(arr3))#取整（靠近零的数）
print(np.fix(arr3))#取整（靠近零的数）
print(np.around(arr3,3))#四舍五入保留三位小数
print(np.floor(arr3))#向下取整
print(np.ceil(arr3))#向上取整