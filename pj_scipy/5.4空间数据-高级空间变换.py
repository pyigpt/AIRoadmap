import warnings
from scipy.spatial.transform import Rotation as R
import numpy as np

# 抑制万向节锁警告（可选）
warnings.filterwarnings("ignore", message="Gimbal lock detected.")

# 1. 创建旋转对象并演示基本旋转操作
rot = R.from_euler('zyx', [15, 30, 45], degrees=True)

original_vector = np.array([1, 0, 0])
rotated_vector = rot.apply(original_vector)
print(f"原始向量: {original_vector}")
print(f"旋转后的向量: {rotated_vector}\n")

print("旋转矩阵:\n", rot.as_matrix(), "\n")
print("四元数:", rot.as_quat(), "\n")

inv_rot = rot.inv()
restored_vector = inv_rot.apply(rotated_vector)
print(f"逆旋转还原的向量: {restored_vector}\n")

# 2. 旋转插值实现
rot1 = R.from_euler('x', 30, degrees=True)
rot2 = R.from_euler('x', 90, degrees=True)

rotvec1 = rot1.as_rotvec()
rotvec2 = rot2.as_rotvec()

times = np.linspace(0, 1, 10)
interp_rotvecs = np.array([rotvec1 + t * (rotvec2 - rotvec1) for t in times])
interp_rots = R.from_rotvec(interp_rotvecs)

# 3. 输出插值结果
print("旋转插值结果（从30°到90°）：")
for t, r in zip(times, interp_rots):
    # 改用'xyz'顺序可减少万向节锁概率（但不能完全避免）
    x_rotation = r.as_euler('xyz', degrees=True)[0]
    print(f"插值系数 t={t:.1f}: 绕X轴旋转 {x_rotation:.1f}°")