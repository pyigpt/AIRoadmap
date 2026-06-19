import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import friedmanchisquare, ks_2samp
from statsmodels.stats.multitest import multipletests

# 设置中文显示（仅用SimHei，避免字体缺失）
plt.rcParams["font.family"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False  # 解决负号显示

# 1. Friedman检验（相关样本的非参数ANOVA）
data1 = [6, 8, 7, 5, 9]
data2 = [7, 9, 8, 6, 8]
data3 = [5, 7, 6, 4, 7]
stat_friedman, p_friedman = friedmanchisquare(data1, data2, data3)

# 2. Kolmogorov-Smirnov检验（分布差异检验）
# 生成两组不同分布的数据
np.random.seed(42)
group1 = np.random.normal(0, 1, 100)  # 正态分布
group2 = np.random.exponential(1, 100)  # 指数分布
stat_ks, p_ks = ks_2samp(group1, group2)

# 3. 多重检验校正
p_values = np.array([0.01, 0.04, 0.03, 0.005, 0.07])  # 示例p值
# Bonferroni校正
reject_bonf, p_bonf, _, _ = multipletests(p_values, alpha=0.05, method='bonferroni')
# FDR控制 (Benjamini-Hochberg)
reject_fdr, p_fdr, _, _ = multipletests(p_values, alpha=0.05, method='fdr_bh')

# 4. 可视化
plt.figure(figsize=(15, 12))

# 4.1 Friedman检验数据可视化
plt.subplot(221)
data_friedman = [data1, data2, data3]
plt.boxplot(data_friedman, tick_labels=['组1', '组2', '组3'],
            patch_artist=True, boxprops={'facecolor': 'lightblue'})
plt.ylabel('观测值')
plt.title(f'Friedman检验数据分布 (统计量={stat_friedman:.3f}, p={p_friedman:.4f})')

# 4.2 KS检验分布对比
plt.subplot(222)
# 绘制核密度曲线
sns.kdeplot(group1, label='组1 (正态分布)', fill=True, alpha=0.5)
sns.kdeplot(group2, label='组2 (指数分布)', fill=True, alpha=0.5)
plt.xlabel('数值')
plt.ylabel('密度')
plt.title(f'KS检验分布对比 (统计量={stat_ks:.3f}, p={p_ks:.4f})')
plt.legend()

# 4.3 多重检验校正对比
plt.subplot(212)
x = np.arange(len(p_values))
width = 0.3
plt.bar(x - width/2, p_values, width, label='原始p值')
plt.bar(x + width/2, p_bonf, width, label='Bonferroni校正')
plt.bar(x + width, p_fdr, width, label='FDR校正')
plt.axhline(0.05, color='red', linestyle='--', label='显著性水平α=0.05')
plt.xticks(x, [f'检验{i+1}' for i in range(len(p_values))])
plt.ylabel('p值')
plt.title('多重检验校正结果对比')
plt.legend()

plt.tight_layout()
plt.show()

# 5. 结果输出
print("=== Friedman检验结果 ===")
print(f"统计量={stat_friedman:.3f}, p={p_friedman:.4f}")
print("说明：用于检验多个相关样本是否来自同一分布（非参数重复测量ANOVA）\n")

print("=== Kolmogorov-Smirnov检验结果 ===")
print(f"统计量={stat_ks:.3f}, p={p_ks:.4f}")
print("说明：用于检验两个样本是否来自同一分布（不依赖分布形式）\n")

print("=== 多重检验校正结果 ===")
print(f"原始p值: {p_values.round(4)}")
print(f"Bonferroni校正后p值: {p_bonf.round(4)}, 拒绝原假设: {reject_bonf}")
print(f"FDR校正后p值: {p_fdr.round(4)}, 拒绝原假设: {reject_fdr}")
print("说明：Bonferroni控制I类错误更严格，FDR在多重比较中更灵敏")