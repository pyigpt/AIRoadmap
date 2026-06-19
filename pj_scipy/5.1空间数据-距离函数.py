#距离函数
#1.1关键距离函数
from scipy.spatial import distance
import numpy as np
from sklearn.metrics.pairwise import manhattan_distances

#准备数据
arr1=np.array([1,2,3])
arr2=np.array([4,5,6])

#欧氏距离（L2范数）
euclidean_dist=distance.euclidean(arr1,arr2)
print(f"欧式距离：{euclidean_dist:.5f}")
#曼哈顿距离（L1范数）
manhattan_dist=distance.cityblock(arr1,arr2)
print(f"曼哈顿距离：{manhattan_dist}")
#切比雪夫距离(L∞范数）
chebyshev_dist=distance.chebyshev(arr1,arr2)
print(f"切比雪夫距离：{chebyshev_dist}")
#余弦相似度
cos_sim=distance.cosine([1,0],[0,1])
print(f"余弦相似度：{cos_sim}")#1.0完全无关

#1.2距离矩阵计算
# 计算3个点之间的相互距离
points = np.array([
    [0, 0],  # 点1
    [1, 1],  # 点2
    [4, 5]   # 点3
])
# 全矩阵计算
full_dist_matrix = distance.cdist(points, points, 'euclidean')
"""
[[0.         1.41421356 6.40312424]
 [1.41421356 0.         5.        ]
 [6.40312424 5.         0.        ]]
"""
# 压缩存储 (节省50%空间)
condensed_dist = distance.pdist(points)
print(condensed_dist)  # [1.41421356, 6.40312424, 5.]