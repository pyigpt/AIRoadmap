import matlab.engine
import numpy as np

# 启动MATLAB引擎
eng = matlab.engine.start_matlab()

# 直接在Python中调用MATLAB函数
result = eng.sqrt(matlab.double([4, 9, 16]))
print(np.array(result))  # 转换为NumPy数组

# 传递NumPy数组到MATLAB
python_array = np.random.rand(3,3)
matlab_array = matlab.double(python_array.tolist())
eng.workspace['py_data'] = matlab_array

# 关闭引擎
eng.quit()