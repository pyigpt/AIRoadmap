import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind, mannwhitneyu

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 生成数据
np.random.seed(42)  # 设置随机种子确保结果可复现
group1 = np.random.normal(5, 1, 30)  # 组1:均值5,标准差1,30个样本
group2 = np.random.normal(6, 1, 35)  # 组2:均值6,标准差1,35个样本

# 独立样本t检验
# 等方差假设
t_stat_eq, p_val_eq = ttest_ind(group1, group2, equal_var=True)
# 不等方差(Welch校正)
t_stat_uneq, p_val_uneq = ttest_ind(group1, group2, equal_var=False)

# Mann-Whitney U检验(非参数)
mw_stat, mw_p = mannwhitneyu(group1, group2, alternative='two-sided')


# 效应量计算(Cohen's d)
def cohen_d(x, y):
    nx, ny = len(x), len(y)
    pooled_std = np.sqrt(((nx - 1) * np.std(x) ** 2 + (ny - 1) * np.std(y) ** 2) / (nx + ny - 2))
    return (np.mean(x) - np.mean(y)) / pooled_std


effect_size = cohen_d(group1, group2)

# 可视化
plt.figure(figsize=(12, 6))

# 绘制箱线图 - 将labels改为tick_labels消除警告
plt.subplot(121)
plt.boxplot([group1, group2], tick_labels=['组1', '组2'], patch_artist=True,
            boxprops={'facecolor': 'lightblue'}, medianprops={'color': 'red'})
plt.ylabel('数值')
plt.title('两组数据分布对比')

# 绘制核密度图
plt.subplot(122)
plt.hist(group1, bins=10, alpha=0.5, density=True, label='组1')
plt.hist(group2, bins=10, alpha=0.5, density=True, label='组2')
plt.axvline(np.mean(group1), color='blue', linestyle='--', label=f'组1均值:{np.mean(group1):.2f}')
plt.axvline(np.mean(group2), color='orange', linestyle='--', label=f'组2均值:{np.mean(group2):.2f}')
plt.xlabel('数值')
plt.ylabel('密度')
plt.title('两组数据分布密度')
plt.legend()

plt.tight_layout()
plt.show()

# 结果输出
print("=== 独立样本检验结果 ===")
print(f"等方差t检验: t={t_stat_eq:.3f}, p={p_val_eq:.4f}")
print(f"Welch校正t检验: t={t_stat_uneq:.3f}, p={p_val_uneq:.4f}")
print(f"Mann-Whitney U检验: U={mw_stat:.1f}, p={mw_p:.4f}")
print(f"效应量Cohen's d: {effect_size:.3f} (绝对值>0.8为大效应)")
