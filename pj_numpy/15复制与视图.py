import numpy as np
arr=np.array((1,23,33,33,44))
new_arr=arr.copy()#创建副本
new_arr[0]=22
print(arr,new_arr)
arr1=arr.view()#创建视图
arr[0]=12#更改原数组，视图也会改变
print(arr,arr1)
arr1[0]=35#更改视图数据，原数组也会跟着改变
print(arr,arr1)
print(arr.base,new_arr.base,arr1.base)#打印属性，检查副本和视图是否拥有数据None是有数据