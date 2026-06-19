import numpy as np
#三角函数
print(np.round(np.cos(np.pi/2),2))
print(np.sin(np.pi/2))
arr1=np.array([0,np.pi/3,np.pi/2,2*np.pi/3,3*np.pi/4])
print(np.sin(arr1))#输出整个数组的
arr2=np.array([90,180,270,360])
print(np.deg2rad(arr2))#度数转弧度
print(np.rad2deg(arr1))#弧度转度数
print(np.arcsin(1.0))#求角度
a,b=3,4#两直角边求斜边
print(np.hypot(a,b))
#双曲线
print(np.sinh(np.pi/2))
print(np.cosh(arr1))
print(np.arcsinh(1.0))#求弧度值
arr3=np.array((0.1,0.2,0.5))
print(np.arctanh(arr3))#对应角度
