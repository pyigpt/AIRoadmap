import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import ttest_rel, wilcoxon, f_oneway, kruskal
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# 设置中文显示
plt.rcParams["font.family"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 1.配对样本检验
# 数据准备
pre_test = np.array([20, 22, 19, 24, 25])
post_test = np.array([23, 25, 22, 26, 28])
diff = post_test - pre_test  # 差值用于可视化

# 执行检验
t_stat, p_val_t = ttest_rel(pre_test, post_test)  # 配对t检验
stat_w, p_val_w = wilcoxon(pre_test, post_test)  # Wilcoxon符号秩检验

# 2.方差分析(ANOVA)
# 生成三组数据
np.random.seed(42)
group1 = np.random.normal(5, 1, 20)
group2 = np.random.normal(6, 1, 20)
group3 = np.random.normal(4, 1, 20)

# 单因素ANOVA
f_stat, p_val_anova = f_oneway(group1, group2, group3)

# 事后检验(Tukey HSD)
data = np.concatenate([group1, group2, group3])
groups = ['组1'] * 20 + ['组2'] * 20 + ['组3'] * 20
tukey = pairwise_tukeyhsd(endog=data, groups=groups, alpha=0.05)

# Kruskal-Wallis检验(非参数ANOVA替代)
kw_stat, kw_p = kruskal(group1, group2, group3)

# 3.可视化
plt.figure(figsize=(15, 10))

# 3.1配对检验可视化
plt.subplot(221)
x = np.arange(len(pre_test))
width = 0.35
plt.bar(x - width / 2, pre_test, width, label='干预前')
plt.bar(x + width / 2, post_test, width, label='干预后')
plt.ylabel('分数')
plt.title('干预前后分数对比')
plt.xticks(x, [f'个体{i + 1}' for i in x])
plt.legend()

# 3.2差值可视化
plt.subplot(222)
plt.bar(x, diff, color='green')
plt.axhline(0, color='red', linestyle='--')
plt.ylabel('干预后-干预前')
plt.title('个体分数差值')
plt.xticks(x, [f'个体{i + 1}' for i in x])

# 3.3ANOVA数据可视化
plt.subplot(223)
data_box = [group1, group2, group3]
plt.boxplot(data_box, tick_labels=['组1', '组2', '组3'], patch_artist=True,
            boxprops={'facecolor': 'lightblue'}, medianprops={'color': 'red'})
plt.ylabel('数值')
plt.title('三组数据分布(ANOVA)')

# 3.4ANOVA事后检验结果可视化
tukey_df = pd.DataFrame(data=tukey._results_table.data[1:],
                        columns=tukey._results_table.data[0])
plt.subplot(224)
significant = tukey_df['reject'] == True
plt.scatter(range(len(tukey_df)), tukey_df['meandiff'],
            c=['red' if s else 'blue' for s in significant],
            label='均值差异')
plt.axhline(0, color='gray', linestyle='--')
plt.xticks(range(len(tukey_df)),
           [f"{r['group1']} vs {r['group2']}" for _, r in tukey_df.iterrows()],
           rotation=45, ha='right')
plt.ylabel('均值差异')
plt.title('Tukey HSD事后检验')
plt.legend()

plt.tight_layout()
plt.show()

# 4.结果输出
print("=== 配对样本检验结果 ===")
print(f"配对t检验: t={t_stat:.3f}, p={p_val_t:.4f}")
print(f"Wilcoxon符号秩检验: 统计量={stat_w}, p={p_val_w:.4f}\n")

print("=== 方差分析结果 ===")
print(f"单因素ANOVA: F={f_stat:.3f}, p={p_val_anova:.4f}")
print("Tukey HSD事后检验:")
print(tukey)
print(f"\nKruskal-Wallis检验: 统计量={kw_stat:.3f}, p={kw_p:.4f}")
