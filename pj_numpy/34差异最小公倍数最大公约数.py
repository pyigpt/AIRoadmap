import numpy as np
arr=np.array([1,23,4,55,66])
print(np.diff(arr))#输出第一次每两个对应相邻的差
print(np.diff(arr,n=2))#输出第二次相邻差
#最小公倍数
a,b=4,5
print(np.lcm(a,b))#两个数最小公倍数
arr1=np.array([11,22,33])
print(np.lcm.reduce(arr1))#数组里面最小公倍数
print(np.lcm.reduce(np.arange(1,11)))#1-10里面的最小公倍数
#最大公约数
c,d=3,6
print(np.gcd(c,d))#两个数的
print(np.gcd.reduce(arr1))#数组里面的最大公约数
print(np.gcd.reduce(np.arange(1,11)))#1-10里面的最大公约数