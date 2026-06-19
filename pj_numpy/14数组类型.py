#i - 整数 b - 布尔值 u - 无符号整数
#f - 浮点数 c - 复数浮点数 m - 时间差 M - 日期时间
#O - 对象 S - 字符串 U - Unicode 字符串 V - 用于其他类型（void）的固定内存块
import numpy as np
arr=np.array((1,2,3,4))
print(arr.dtype)#输出数据类型
arr1=np.array((1,2,3,4),dtype='S')#换成字符串型
print(arr1,arr1.dtype)
arr2=np.array((1.3,3.2,1.2))
print(arr2.astype('i'),(arr2.astype('i8').dtype))#换成整型