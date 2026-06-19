import pandas as pd
import numpy as np

# 生成数据的行数
row_num = 150
# 随机生成 Duration 数据，范围在 15 到 300 之间
duration = np.random.randint(15, 301, size=row_num)
# 随机生成 Pulse 数据，范围在 80 到 150 之间
pulse = np.random.randint(80, 151, size=row_num)
# 随机生成 Maxpulse 数据，范围在 100 到 180 之间
max_pulse = np.random.randint(100, 181, size=row_num)
# 随机生成 Calories 数据，范围在 50 到 1600 之间，保留一位小数
calories = np.round(np.random.uniform(50, 1600, size=row_num), 1)
# 让部分 Calories 数据为缺失值（模拟原始数据的情况）
calories[np.random.choice(row_num, size=int(row_num * 0.1), replace=False)] = np.nan

# 构建 DataFrame
data = {
    "Duration": duration,
    "Pulse": pulse,
    "Maxpulse": max_pulse,
    "Calories": calories
}
df = pd.DataFrame(data)

# 保存为 csv 文件
df.to_csv('data1.csv', index=False)
print("data1.csv 文件已成功生成")