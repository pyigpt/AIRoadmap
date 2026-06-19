#均匀分布
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns
#print(random.uniform(size=(2,3)))#随机均匀样本
#sns.displot(random.uniform(size=1000),kind="kde")
plt.show()
#物流分配平均值1，默认0，标准差2，默认为1，形状2*3
print(random.logistic(loc=1,scale=2,size=(2,3)))
sns.displot(random.logistic(size=1000),kind="kde")
#plt.show()
#物流分配与正态分布的区别
data={
    "normal":random.normal(scale=2,size=1000),
    "logistic":random.logistic(size=1000)
}
sns.displot(data,kind="kde")
plt.show()