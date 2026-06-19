import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import chisquare, chi2_contingency, pearsonr, spearmanr, kendalltau

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 1.卡方检验
# 1.1拟合优度检验
observed = np.array([30, 20, 25, 25])  # 观测频数
expected = np.array([25, 25, 25, 25])  # 理论频数
chi2_goodness, p_goodness = chisquare(f_obs=observed, f_exp=expected)

# 1.2独立性检验
cont_table = np.array([
    [50, 30],  # 行1
    [20, 40]  # 行2
])
chi2_indep, p_indep, dof_indep, expected_indep = chi2_contingency(cont_table)

# 2.相关性检验
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])
# 添加一些噪声使关系更真实
np.random.seed(42)
y_noise = y + np.random.normal(0, 0.5, len(y))

# 计算各种相关系数
corr_pearson, p_pearson = pearsonr(x, y_noise)
rho_spearman, p_spearman = spearmanr(x, y_noise)
tau_kendall, p_kendall = kendalltau(x, y_noise)

# 3.可视化
plt.figure(figsize=(15, 10))

# 3.1拟合优度检验可视化
plt.subplot(221)
bar_width = 0.35
x_pos = np.arange(len(observed))
plt.bar(x_pos - bar_width / 2, observed, bar_width, label='观测频数')
plt.bar(x_pos + bar_width / 2, expected, bar_width, label='理论频数')
plt.xlabel('类别')
plt.ylabel('频数')
plt.title(f'拟合优度检验 (χ²={chi2_goodness:.3f}, p={p_goodness:.4f})')
plt.xticks(x_pos, [f'类别{i + 1}' for i in range(len(observed))])
plt.legend()

# 3.2独立性检验可视化
plt.subplot(222)
sns.heatmap(cont_table, annot=True, fmt='d', cmap='Blues',
            xticklabels=['列1', '列2'], yticklabels=['行1', '行2'])
plt.title(f'列联表独立性检验 (χ²={chi2_indep:.3f}, p={p_indep:.4f})')

# 3.3相关性检验可视化
plt.subplot(212)
plt.scatter(x, y_noise, color='blue', label='数据点')
# 绘制回归线
z = np.polyfit(x, y_noise, 1)
p = np.poly1d(z)
plt.plot(x, p(x), "r--", label=f'回归线 (y={z[0]:.2f}x+{z[1]:.2f})')

plt.xlabel('x变量')
plt.ylabel('y变量')
plt.title('相关性检验数据分布')
plt.legend()

# 添加相关系数文本
plt.text(1.1, max(y_noise) - 0.5,
         f'Pearson相关: r={corr_pearson:.3f}, p={p_pearson:.4f}',
         bbox=dict(facecolor='white', alpha=0.8))
plt.text(1.1, max(y_noise) - 1.2,
         f'Spearman秩相关: ρ={rho_spearman:.3f}, p={p_spearman:.4f}',
         bbox=dict(facecolor='white', alpha=0.8))
plt.text(1.1, max(y_noise) - 1.9,
         f'Kendall Tau: τ={tau_kendall:.3f}, p={p_kendall:.4f}',
         bbox=dict(facecolor='white', alpha=0.8))

plt.tight_layout()
plt.show()

# 4.结果输出
print("=== 卡方检验结果 ===")
print(f"拟合优度检验: χ²={chi2_goodness:.3f}, p={p_goodness:.4f}")
print(f"独立性检验: χ²={chi2_indep:.3f}, p={p_indep:.4f}, 自由度={dof_indep}\n")

print("=== 相关性检验结果 ===")
print(f"Pearson相关系数: r={corr_pearson:.3f}, p={p_pearson:.4f} (适用于线性关系)")
print(f"Spearman秩相关: ρ={rho_spearman:.3f}, p={p_spearman:.4f} (适用于单调关系)")
print(f"Kendall's Tau: τ={tau_kendall:.3f}, p={p_kendall:.4f} (适用于有序分类数据)")
