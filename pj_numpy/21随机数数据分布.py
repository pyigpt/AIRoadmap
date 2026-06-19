from numpy import random
import numpy as np
print(random.randint(200))#零到199的数
print(random.rand())#返回0到1的小数
print(random.randint(1000,size=5))#生成一维数组
print(random.randint(1000,size=(3,5)))#生成三行五列的二维数组
print(random.rand(2,2))#生成两行两列的浮点二维数组
x=np.array((1,2,3,45,6,7))
print(random.choice(x))#生成数组内随机数
print(random.choice(x,size=(2,2)))#生成数组内数字的随机二维数组
#数据分布,p里面设置概率
print(random.choice([1,3,5,6],p=[0.2,0.5,0.3,0.0],size=(10)))
print(random.choice([1,2,3,4],p=[0.1,0.7,0.1,0.1],size=(3,4)))