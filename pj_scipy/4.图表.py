#概率密度函数 (PDF) 绘图
from scipy.stats import norm
import matplotlib.pyplot as plt
import numpy as np

#设置中文字符和负号显示
plt.rcParams['font.sans-serif'] = ['SimHei']#系统有这个字体
plt.rcParams['axes.unicode_minus'] = False#负号显示
#概率密度函数（PDF）
x=np.linspace(-4,4,100)
#plt.plot(x,norm.pdf(x),label="标准正态分布")
#plt.title("概率密度函数（PDF）")
#累积分布函数（CDF）
#plt.plot(x,norm.cdf(x),'r-',label="CDF")
#plt.title("累积分布函数（CDF）")
#多分布对比
from scipy.stats import t
df = 10  # 自由度
#plt.plot(x, t.pdf(x, df), label=f't分布 (df={df})')

#直方图+分布拟合
data = np.random.normal(0, 1, 1000)
#plt.hist(data, bins=30, density=True, alpha=0.6, color='g')
# 拟合正态分布
mu, sigma = norm.fit(data)
#plt.plot(x, norm.pdf(x, mu, sigma), 'k--', linewidth=2)
#plt.title("直方图与拟合曲线")

#分位数-分布图 Q-Qplot
from scipy.stats import probplot
probplot(data, dist="norm", plot=plt)
#plt.title("Q-Q Plot (检验正态性)")
#箱线图与统计量
stats = [np.min(data), np.percentile(data, 25), np.median(data),
         np.percentile(data, 75), np.max(data)]
#plt.boxplot(data, vert=False)
#plt.yticks([1], ['数据分布'])
#plt.title(f"箱线图\n中位数={stats[2]:.2f}")
#多组数据对比
#data2 = np.random.standard_t(df=5, size=1000)
#plt.boxplot([data, data2], tick_labels=['正态', 't分布'])

#二维数据可视化
#散点图与相关性
from scipy.stats import pearsonr
x = np.random.rand(100)
y = 2*x + np.random.normal(0, 0.1, 100)
#plt.scatter(x, y, alpha=0.5)
r, _ = pearsonr(x, y)
#plt.title(f"Pearson r = {r:.2f}")
#等高线图 (二维分布)
from scipy.stats import multivariate_normal
mean = [0, 0]
cov = [[1, 0.5], [0.5, 1]]
X, Y = np.mgrid[-3:3:.1, -3:3:.1]
pos = np.dstack((X, Y))
rv = multivariate_normal(mean, cov)
#plt.contour(X, Y, rv.pdf(pos))
#plt.colorbar()

#高级统计图表
#误差条形图
groups = ['A', 'B', 'C']
means = [1, 2.5, 1.7]
std_devs = [0.2, 0.4, 0.3]
#plt.errorbar(groups, means, yerr=std_devs, fmt='o', capsize=5)
#plt.ylabel("测量值")
#累积分布对比
#plt.plot(np.sort(data), np.linspace(0, 1, len(data)), label='经验CDF')
#plt.plot(x, norm.cdf(x), 'r--', label='理论CDF')

#图形参数优化
#科学绘图样式
plt.rcParams.update({
    'font.size': 12,
    'figure.figsize': (8, 6),  # 图形大小
    'axes.grid': True,         # 显示网格
    'grid.alpha': 0.5,         # 网格透明度
    'axes.spines.top': False,  # 不显示顶部边框
    'axes.spines.right': False # 不显示右侧边框
})
# 示例：绘制一个简单的图形
x = np.linspace(0, 10, 100)
y = np.sin(x)
plt.figure()
plt.plot(x, y, 'b-', linewidth=2, label='正弦曲线')
plt.title('示例图表')
plt.xlabel('X轴')
plt.ylabel('Y轴')
plt.legend()
# 输出高清图片 - 确保在绘制图形后调用
plt.savefig('plot.png', dpi=300, bbox_inches='tight')
plt.show()  # 显示图形

#plt.legend()
#plt.show()

