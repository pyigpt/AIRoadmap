import numpy as np
from scipy.sparse import csr_matrix
matrix=np.array([[4,0,5],[2,0,0],[11,23,44]])
new_matrix=csr_matrix(matrix)#稀疏数据
print(new_matrix)#输出有用数据位置和数字

#构造COO格式
from scipy.sparse import coo_matrix
rows=np.array([0,0,0,1,2])
cols=np.array([0,1,2,0,1])
data=np.array([1,2,3,4,5])
matrix2=coo_matrix((data,(rows,cols)),shape=(3,3))
print(matrix2)

#格式转换csr-->csc
csc_matrix=matrix2.tocsc()
#转稠密矩阵
dense_array=matrix2.toarray()
print("csc格式：",csc_matrix)
print("稠密矩阵：",dense_array)

#矩阵计算
result1=matrix2.dot(matrix2.T)#矩阵乘法
print((result1.toarray()))
print("csc矩阵1：",csc_matrix.toarray())
#元素级运算
csc_matrix.data += 1#所有非零元素+1
print("csc矩阵2：",csc_matrix.toarray())
#切片操作
print(csc_matrix[1:3,0:2].toarray())
