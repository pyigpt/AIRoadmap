import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d
from math import factorial

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False


# 定义原函数及其高阶导数
def f(x):
    """被插值的原函数"""
    return np.sin(2 * np.pi * x)  # 选择sin函数便于计算高阶导数


def f_derivative(x, n):
    """计算原函数的n阶导数"""
    # sin(2πx)的n阶导数为(2π)^n * sin(2πx + nπ/2)
    return (2 * np.pi) ** n * np.sin(2 * np.pi * x + n * np.pi / 2)


# 生成插值节点
x_nodes = np.linspace(0, 1, 6)  # 6个节点
y_nodes = f(x_nodes)
h = max(np.diff(x_nodes))  # 最大节点间隔

# 生成密集测试点
x_test = np.linspace(0, 1, 1000)
y_true = f(x_test)

# 比较不同次数的多项式插值
degrees = [1, 2, 3, 5]  # 插值多项式次数
colors = ['b', 'g', 'r', 'm']
labels = [f'{d}次多项式插值' for d in degrees]

# 创建图形
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10))

# 绘制原函数和插值结果
ax1.plot(x_test, y_true, 'k-', linewidth=2, label='原函数 sin(2πx)')
for i, deg in enumerate(degrees):
    # 创建插值函数
    interp_func = interp1d(x_nodes, y_nodes, kind=deg)
    y_interp = interp_func(x_test)

    # 绘制插值曲线
    ax1.plot(x_test, y_interp, f'{colors[i]}--', label=labels[i])

    # 计算实际误差
    error = np.abs(y_true - y_interp)

    # 计算理论误差上限 (误差估计公式)
    # 误差公式: |f(x)-p(x)| ≤ h^(k+1)/(4(k+1)) * max|f^(k+1)|
    k = deg
    max_derivative = np.max(np.abs(f_derivative(x_test, k + 1)))
    error_bound = (h ** (k + 1)) / (4 * (k + 1)) * max_derivative

    # 绘制误差和理论上限
    ax2.plot(x_test, error, f'{colors[i]}-', label=f'{deg}次插值实际误差')
    ax2.plot(x_test, np.ones_like(x_test) * error_bound, f'{colors[i]}:',
             label=f'{deg}次插值理论误差上限')

# 美化图形
ax1.scatter(x_nodes, y_nodes, color='black', s=50, zorder=3, label='插值节点')
ax1.set_title('不同次数多项式插值结果对比')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.legend()
ax1.grid(True, alpha=0.3)

ax2.set_title('插值误差与理论误差上限对比')
ax2.set_xlabel('x')
ax2.set_ylabel('误差值')
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# 打印误差估计公式
print("插值误差估计公式:")
print("|f(x) - p(x)| ≤ h^(k+1)/(4(k+1)) * max|f^(k+1)|")
print("其中:")
print("  f(x)  - 原函数")
print("  p(x)  - k次插值多项式")
print("  h     - 最大节点间隔")
print("  f^(k+1) - f(x)的k+1阶导数")
