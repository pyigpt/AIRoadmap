import numpy as np
arr1=np.array((1,22,33,44,555,666,21,12))#创建一个一维数组
print(arr1[1:5],arr1[:5])#第二个数到第五个数以及前五个
print(arr1[1:5:2])#一次走两步
print(arr1[-4:])#后四个,每次不计最后一个数
arr2=np.array(((1,2,3,4,5),(5,6,7,8,78)))
print(arr2,arr2[1,3])#二维数组第二第四个数
print(arr2[0:2,3])#两数组的第四个数
print(arr2[0:2,:3])#两个数组的前三个数