from numpy import random
import numpy as np
arr=np.array((11,22,33,44,55))
random.shuffle(arr)#洗牌打乱顺序，改变原数组
print(arr)
print(arr,random.permutation(arr))#原数组不变
#导入两个包
import matplotlib.pyplot as plt
import seaborn as sns
sns.histplot((0,2,3,4,5,6))#绘制有直方图的
#分布直方图 + 核密度估计图
sns.displot((0,2,3,4,5,6),kind="hist",kde=True)
sns.displot((0,2,3,4,5,6),kind="kde")#绘制没有直方图的,随机分布
plt.show()