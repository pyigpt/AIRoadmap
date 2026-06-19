import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.interpolate import RectBivariateSpline, griddata

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 二维网格插值
x = np.linspace(0, 4, 5)
y = np.linspace(0, 5, 6)
z = np.random.rand(6, 5)  # 维度顺序(y,x)

# 创建插值函数
interp_func = RectBivariateSpline(y, x, z)

# 新插值点
x_new = np.linspace(0, 4, 50)
y_new = np.linspace(0, 5, 60)
z_new = interp_func(y_new, x_new)

# 绘制网格插值结果
fig = plt.figure(figsize=(15, 6))

ax1 = fig.add_subplot(121, projection='3d')
X, Y = np.meshgrid(x, y)
X_new, Y_new = np.meshgrid(x_new, y_new)
ax1.scatter(X, Y, z, color='red', s=50, label='原始数据点')
ax1.plot_surface(X_new, Y_new, z_new, cmap='viridis', alpha=0.7)
ax1.set_title('二维网格插值结果')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_zlabel('z')
ax1.legend()

# 散乱数据插值
points = np.random.rand(100, 2)  # 100个2D点
values = np.sin(points[:, 0]) + np.cos(points[:, 1])

# 定义输出网格
grid_x, grid_y = np.mgrid[0:1:100j, 0:1:200j]

# 执行插值
grid_z = griddata(points, values, (grid_x, grid_y), method='cubic')

# 绘制散乱数据插值结果
ax2 = fig.add_subplot(122, projection='3d')
ax2.scatter(points[:, 0], points[:, 1], values, color='red', s=30, label='原始散点')
ax2.plot_surface(grid_x, grid_y, grid_z, cmap='plasma', alpha=0.7)
ax2.set_title('散乱数据插值结果')
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_zlabel('z')
ax2.legend()

plt.tight_layout()
plt.show()
