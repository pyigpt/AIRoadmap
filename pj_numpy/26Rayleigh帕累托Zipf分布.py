from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns
#Rayleigh分布尺度为2、大小为2x3的瑞利分布样本
#print(random.rayleigh(scale=2,size=(2,3)))
#sns.displot(random.rayleigh(size=1000),kind="kde")
#plt.show()
#帕累托分布,形状为2，大小为2*3
#print(random.pareto(a=2,size=(2,3)))
#sns.displot(random.pareto(a=2,size=1000))
#plt.show()
#齐夫分布a为分布参数
print(random.zipf(a=2,size=(2,3)))
x=random.zipf(a=2,size=1000)
sns.displot(x[x<10])#一千样本记录小于十的样本
plt.show()