#1.1保存数据到MATLAB
from scipy.io import savemat
import numpy as np
import scipy.sparse
# 准备数据
python_array = np.random.rand(3, 3)
sparse_matrix = scipy.sparse.eye(3)  # 稀疏矩阵示例
# 保存为MATLAB文件
savemat('output.mat', {
    'array1':[1,23,34,45,6],
    'dense_array': python_array,
    'sparse_matrix': sparse_matrix,
    'metadata': {'creator': 'Python', 'version': 3.13}
})
#1.2从MATLAB加载数据(.mat文件）
from scipy.io import loadmat
# 加载MATLAB文件
data = loadmat('output.mat')  #返回字典结构

# 提取变量
matlab_array = data['array1']  # 假设mat文件中包含变量'array1'
print(type(matlab_array))      # <class 'numpy.ndarray'>
print(f"数组形状: {matlab_array.shape}")

# 处理压缩格式 (MATLAB v7.3+的HDF5格式),上面是7.2版本下loadmat保存的
#import h5py
#with h5py.File('output.mat', 'r') as f:
    # 打印文件里所有的数据集（变量名）
    #print(list(f.keys()))

#with h5py.File('output.mat', 'r') as f:
 #   hdf5_array = np.array(f['/array1'])  #需要完整路径