import numpy as np
#对数
print(np.log2(np.arange(1,10)))#以2为底1到9的对数
print(np.log10(np.arange(1,10)))#以10为底1到9的对数
#以任意底的对数
from math import log
nplog=np.frompyfunc(log,2,1)
print(nplog(100,25))#以二十五为底
#求和
arr1=np.array([1,2,3,4,5])
arr2=np.array([11,12,13,14,15])
print(np.add(arr1,arr2))#两列表数组索引求和
print(np.sum([arr1,arr2]))#所有数求和
print(np.sum([arr1,arr2],axis=1))#指定两数组分别求和
print(np.cumsum(arr1))#积累求和1，1+2，1+2+3……
#乘积
print(np.prod(arr1))#数组1里面的乘积
print(np.prod([arr1,arr2]))#数组1的乘积与数组2的乘积的乘积
print(np.prod([arr1,arr2],axis=1))#分开的乘积
print(np.cumprod([arr1,arr2]))#累积乘积
