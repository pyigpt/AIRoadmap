#凸包计算
from scipy.spatial import ConvexHull
import numpy as np
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei"]
# 生成随机点集
points = np.random.rand(30, 2)
# 计算凸包
hull = ConvexHull(points)
# 可视化
plt.plot(points[:, 0], points[:, 1], 'o')
for simplex in hull.simplices:
    plt.plot(points[simplex, 0], points[simplex, 1], 'k-')
# 获取凸包顶点
print(f"凸包顶点索引: {hull.vertices}")
print(f"凸包面积: {hull.volume:.4f}")  # 2D中volume表示面积

#Delaunay三角剖分
from scipy.spatial import Delaunay
tri = Delaunay(points)
# 可视化
plt.triplot(points[:,0], points[:,1], tri.simplices)
plt.plot(points[:,0], points[:,1], 'o')
# 查询点所在的三角形
test_point = [0.5, 0.5]
triangle_idx = tri.find_simplex(test_point)
print(f"点所在的三角形索引: {triangle_idx}")
# 获取三角形顶点
if triangle_idx >= 0:
    vertices = tri.simplices[triangle_idx]
    print(f"三角形顶点坐标:\n{points[vertices]}")

plt.title(f"凸包计算 (面积={hull.volume:.2f})")
plt.show()