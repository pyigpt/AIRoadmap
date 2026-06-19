#"形状"、"重塑"和"迭代"是三个不同的概念
import numpy as np
arr1=np.array(((11,22,33),(55,44,33)))
print(arr1.shape)#返回每个级别的维度
arr2=np.array((1,2,4),ndmin=5)
print(arr2.shape)#返回五维数组，最底下数组为3维
#重塑
arr3=np.array((1,2,3,4,5,6,7,8,9,0,1,2))
arr4=arr3.reshape(4,3)#重塑数组为二维的四组三个元素的数组
print(arr4)
arr5=arr3.reshape(2,3,2)
print(arr5,arr5.base)#查看他的属性，视图就会全部输出
arr6=arr5.reshape(-1)#转换为一维数组
print(arr6)
for x in arr3:
    print(x,end=" ")#遍历所有元素
print()
for x in arr4:
    print(x,end=" ")#遍历所有行
print()
for x in arr4:
    for y in x:
        print(y,end=" ")#遍历所有元素
    print()
for x in np.nditer(arr6):#遍历数组标量
    print(x,end=" ")
print()
for idx,x in np.ndenumerate(arr4):
    print(idx,x,end=" ")