#稀疏矩阵转换
# MATLAB稀疏矩阵 → SciPy
from scipy.io import loadmat
from scipy.io import savemat
data = loadmat('output.mat')
matlab_sparse = data['sparse_matrix']
print(type(matlab_sparse))  # <class 'scipy.sparse.csc_matrix'>

# SciPy稀疏矩阵 → MATLAB
from scipy.sparse import random
sp_matrix = random(5, 5, density=0.1, format='csr')
savemat('data.mat', {'sp_data': sp_matrix})

#结构体和元胞数组
# 处理MATLAB结构体
mat_data = loadmat('data1.mat')
person = mat_data['person'][0,0]  # MATLAB结构体变为numpy.void
print(f"姓名: {person['name'][0]}, 年龄: {person['age'][0][0]}")

# 处理元胞数组
cell_array = mat_data['cell_data']
first_element = cell_array[0,0][0]  # 嵌套索引访问