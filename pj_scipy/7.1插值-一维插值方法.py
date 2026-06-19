import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d, CubicSpline

#设置中文字符和负号显示
plt.rcParams['font.sans-serif'] = ['SimHei']#系统有这个字体
plt.rcParams['axes.unicode_minus'] = False#负号显示

# 原始数据点
x = np.array([0, 1, 2, 3, 4])
y = np.array([0, 2, 1, 3, 4])

# 创建插值函数
f_linear = interp1d(x, y, kind='linear')  # 线性插值
f_cubic = interp1d(x, y, kind='cubic')  # 三次样条插值
cs = CubicSpline(x, y, bc_type='natural')  # 带自然边界条件的三次样条

# 生成插值点
x_new = np.linspace(0, 4, 100)  # 更密集的点用于绘制平滑曲线
y_linear = f_linear(x_new)
y_cubic = f_cubic(x_new)
y_cs = cs(x_new)

# 创建图形
plt.figure(figsize=(10, 6))

# 绘制原始数据点
plt.scatter(x, y, color='red', s=100, zorder=3, label='原始数据点')

# 绘制插值曲线
plt.plot(x_new, y_linear, 'b-', label='线性插值')
plt.plot(x_new, y_cubic, 'g--', label='三次样条插值')
plt.plot(x_new, y_cs, 'm-.', label='自然边界三次样条')

# 添加标题和标签
plt.title('不同插值方法的效果对比', fontsize=15)
plt.xlabel('x值', fontsize=12)
plt.ylabel('y值', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=12)

# 调整布局并显示
plt.tight_layout()
plt.show()
