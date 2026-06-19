#KD树构建与查询
from scipy.spatial import cKDTree  # C语言实现，性能更优
import matplotlib.pyplot as plt
import numpy as np

# 设置中文字体
plt.rcParams["font.family"] = ["SimHei"]
# 生成随机数据
np.random.seed(42)
data_points = np.random.rand(100, 2)  # 100个2维点
# 构建KD树
tree = cKDTree(data_points)
# 单点查询
query_point = [0.5, 0.5]
dist, idx = tree.query(query_point, k=3)  # 找最近的3个点
print(f"最近邻索引: {idx}, 距离: {dist}")
# 可视化
plt.scatter(data_points[:,0], data_points[:,1], c='blue', label='数据点')
plt.scatter(query_point[0], query_point[1], c='red', s=100, label='查询点')
plt.scatter(data_points[idx,0], data_points[idx,1],
           edgecolors='black', facecolors='none', s=200, label='最近邻')

#高级查询功能
# 批量查询 (多个目标点)
targets = np.random.rand(5, 2)
distances, indices = tree.query(targets, k=2)  # 每个点找2个最近邻
# 半径搜索
radius = 0.2
results = tree.query_ball_point(targets, r=radius)  # 返回每个点的半径内邻居列表
# 并行加速 (使用所有CPU核心)
tree.query(targets, k=3, workers=-1)
plt.legend()
plt.show()