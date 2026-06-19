import numpy as np#导入数组包
arr1=np.array(145)#创建零维数组
print(arr1)
arr2=np.array([1,2,33,22,11])#创建一维数组
print(arr2)
arr3=np.array([[1,2,3],[2,3,4],[1,22,33]])#创建二维数组
print(arr3)
arr4=np.array([[[1,23,3],[1,22,33]],[[1,5,3],[1,25,6]]])#创建三维数组
print(arr4)
print(arr4.ndim)#查看维度
arr5=np.array([1,2,3,4],ndmin=5)#五维数组
print(arr5,arr5.ndim)

#数组索引
print(arr2)
print(arr2[0],arr2[1])#arr1的前两个
print(arr2[1]+arr2[2])#2,3相加
print(arr3,arr3[0,0]+arr3[2,2])#访问二维数组先行再列，用逗号隔开
print(arr4,arr4[0,1,1])#访问三维数组。第一个数组里面的第二个数组的第二个数