import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import ttest_1samp, wilcoxon, shapiro

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

#1. 数据准备
data = np.array([3.1, 3.5, 2.9, 3.2, 3.7])
popmean = 3.0  #假设的总体均值/中位数

#2. 单样本t检验
t_stat, p_val_t = ttest_1samp(data, popmean=popmean)

#3. 单样本Wilcoxon检验（检验中位数）
diff = data - popmean  #与假设中位数的差值
stat_w, p_val_w = wilcoxon(diff, alternative='two-sided')  #双侧检验

#4. 可视化：数据分布 + 检验目标
plt.figure(figsize=(10, 6))
plt.scatter(range(len(data)), data, color='red', label='样本数据', s=80)
plt.axhline(popmean, color='gray', linestyle='--', linewidth=2, label=f'假设总体均值/中位数: {popmean}')
plt.text(0.2, 3.6, f't检验: t={t_stat:.3f}, p={p_val_t:.4f}', fontsize=12, color='blue')
plt.text(0.2, 3.5, f'Wilcoxon检验: 统计量={stat_w}, p={p_val_w:.4f}', fontsize=12, color='green')
plt.ylim(2.8, 3.8)
plt.xlabel('样本索引', fontsize=12)
plt.ylabel('观测值', fontsize=12)
plt.title('单样本t检验 vs Wilcoxon检验效果对比', fontsize=14)
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

#5. 结果解读打印
print("=== 结果解读 ===")
print(f"t检验: 比较样本均值与 {popmean} 的差异")
print(f"  - t统计量越大，样本均值与 {popmean} 差异越显著")
print(f"  - p值(t检验) = {p_val_t:.4f} → 若 < 0.05，可认为差异显著\n")
print(f"Wilcoxon检验: 比较样本中位数与 {popmean} 的差异（非参数检验）")
print(f"  - 统计量越小，中位数与 {popmean} 差异越显著")
print(f"  - p值(Wilcoxon) = {p_val_w:.4f} → 若 < 0.05，可认为差异显著")

#6. 扩展：正态性检验（判断是否适合t检验）
stat_norm, p_norm = shapiro(data)
print(f"\n正态性检验(Shapiro): p={p_norm:.4f} → 若 > 0.05，可认为近似正态")