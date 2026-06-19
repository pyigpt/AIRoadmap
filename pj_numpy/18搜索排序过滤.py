import numpy as np
arr=np.array((23,11,21,33,56,77,55,433))
print(np.where(arr==433))#查找数字位置，多个也可以
print(np.where(arr%2==0))#查找偶数位置
print(np.searchsorted(arr,33))#二分查找
print(np.searchsorted(arr,33,side="right"))#从右边开始
print(np.sort(arr))#排序，也可以对字符串首字母查询
arr1=(((3,21,11),(11,2,44)))
print(np.sort(arr1))#二维数组两个都会排序
a=[False,True,True,True,False,False,True,False]#过滤数组
print(arr[a])
#创建一个过滤器
A=[]#一个空列表
#保留大于50的数
for x in arr:
    if x>50:
        A.append(True)
    else:
        A.append(False)
print(np.sort(arr[A]))#顺便排个序
#第二种
new_arr=arr>50
arr2=arr[new_arr]
print(new_arr)
print(np.sort(arr2))