from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns
#多项式分布，每次抛六次，每次概率六分之一，记录次数2
print(random.multinomial(n=6,pvals=(1/6,1/6,1/6,1/6,1/6,1/6),size=2))
#指数分布参数为2，默认为1，输出2*3的样本
print(random.exponential(scale=2,size=(2,3)))
sns.displot(random.exponential(size=1000),kind="kde")
plt.show()
#卡方分布
print(random.chisquare(df=2,size=(2,3)))
sns.displot(random.chisquare(df=1,size=1000),kind="kde")
plt.show()