#正态分布
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns
print(random.normal(size=(2,3)))#随机2*3的正态分布
print(random.normal(loc=1,scale=2,size=(2,3)))#均值为1，标准差为2
#正态分布可视化
sns.displot(random.normal(size=1000),kind="kde")
plt.show()
#二项分布,记录十次，一次抛十个硬币，概率0.5
print(random.binomial(n=10,p=0.5,size=10))#生成十个数据点，抛硬币
#每次十个数据，操作一千次
sns.displot(random.binomial(n=10,p=0.5,size=1000))
plt.show()
#判断正态分布和二项分布的差距
date={#正态分布均值50，标准差5，记录次数1000
    "normal":random.normal(loc=50,scale=5,size=1000),
    "binomial":random.binomial(n=100,p=0.5,size=1000)
}#二项分布抛硬币100次，单个概率为0.5，记录次数1000
sns.displot(date,kind="kde")
plt.show()
#泊松分布是一种离散分布，单位时间内事件为3，次数十次
print(random.poisson(lam=3,size=10))
sns.displot(random.poisson(lam=3,size=10))
#正态分布与泊松分布的区别
date2={#正态分布均值50，标准差7，记录次数1000
    "normal":random.normal(loc=50,scale=7,size=1000),
    "poisson":random.poisson(lam=50,size=1000)
}#泊松分布单位时间内出现五十，记录次数一千
sns.displot(date,kind="kde")
plt.show()