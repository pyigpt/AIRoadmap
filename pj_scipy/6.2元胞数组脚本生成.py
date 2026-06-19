import numpy as np
from scipy.io import savemat
from scipy.sparse import random

# 生成稀疏矩阵
sp_matrix = random(5, 5, density=0.1, format='csr', random_state=42)

# 创建MATLAB风格的结构体（使用字典模拟）
person_struct = {
    'name': np.array(['张三'], dtype='U10'),  # 字符串需要用numpy数组包装
    'age': np.array([30]),                   # 数值也用numpy数组包装
    'height': np.array([175.5]),
    'is_student': np.array([False])
}

# 创建MATLAB风格的元胞数组（不同类型的数据）
cell_array = np.empty((2, 2), dtype=object)
cell_array[0, 0] = np.array([1, 2, 3, 4])    # 数组
cell_array[0, 1] = np.array(['苹果', '香蕉'], dtype='U10')  # 字符串数组
cell_array[1, 0] = np.array([[1.5, 2.5], [3.5, 4.5]])  # 二维数组
cell_array[1, 1] = np.array([True, False])   # 布尔值数组

# 保存所有数据到data.mat文件
savemat(
    'data1.mat',
    {
        'sp_data': sp_matrix,        # 稀疏矩阵
        'person': person_struct,     # 结构体
        'cell_data': cell_array      # 元胞数组
    },
    do_compression=True  # 启用压缩
)

print("data1.mat文件已生成，包含：")
print("- 稀疏矩阵: sp_data")
print("- 结构体: person (包含name, age, height, is_student)")
print("- 元胞数组: cell_array (2x2结构，包含多种数据类型)")
