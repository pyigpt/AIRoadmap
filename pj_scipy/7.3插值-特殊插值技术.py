import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import splprep, splev, PchipInterpolator, CubicSpline

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 创建图形
fig = plt.figure(figsize=(12, 5))

# 1. 参数化插值
ax1 = fig.add_subplot(121)

# 生成原始数据
t = np.linspace(0, 1, 10)
x = np.cos(2 * np.pi * t)
y = np.sin(2 * np.pi * t)

# 拟合参数化样条
tck, u = splprep([x, y], s=0)  # s=0表示强制通过所有点

# 高密度采样
u_new = np.linspace(0, 1, 100)
x_new, y_new = splev(u_new, tck)

# 绘制
ax1.plot(x_new, y_new, 'b-', label='参数化样条插值')
ax1.scatter(x, y, color='red', s=50, label='原始数据点')
ax1.set_title('参数化插值(圆形曲线)')
ax1.set_aspect('equal')
ax1.legend()
ax1.grid(True, alpha=0.3)

# 2. 单调性保持插值
ax2 = fig.add_subplot(122)

# 原始数据
x = np.array([0, 2, 3, 5, 6])
y = np.array([1, 3, 2, 4, 1])

# 创建插值函数
pchip = PchipInterpolator(x, y)  # 保持单调性
cs = CubicSpline(x, y)  # 普通三次样条

# 生成插值点
x_new = np.linspace(0, 6, 200)
y_pchip = pchip(x_new)
y_cs = cs(x_new)

# 绘制
ax2.plot(x_new, y_pchip, 'g-', label='PCHIP(保持单调性)')
ax2.plot(x_new, y_cs, 'r--', label='普通三次样条')
ax2.scatter(x, y, color='blue', s=50, label='原始数据点')
ax2.set_title('单调性保持插值对比')
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
