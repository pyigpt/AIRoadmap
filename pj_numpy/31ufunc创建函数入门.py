import numpy as np
a=[2,33,4,5]
b=[11,21,23,45]
c,d=[],[]
#没有ufunc方法,用zip方法
for x,y in zip(a,b):
    c.append(x+y)
print(c)
#使用ufunc
d=np.add(a,b)
print(d)
#自己创建函数
def my_add(x,y):
    return x+y
#func：需要转换的Python函数。nin：输入参数的数量。nout：输出结果的数量。
my_add=np.frompyfunc(my_add,2,1)
print(my_add(a,b))
#检查函数是不是ufunc类型，用type
if type(np.add)==np.ufunc:
    print("true")
else:
    print("false")