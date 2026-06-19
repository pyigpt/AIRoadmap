import pandas as pd
import numpy as np

# 构造含各类“脏数据”的字典
data = {
    # 课程名称：含空值、错误格式（混入数字的字符串）
    "Course": ["Math", "", "English", "Science", "PE", "Art", "Music", "123Wrong", "History", "Math"],
    # 成绩：含空值、错误数据（超出 0-100 范围）
    "Score": [90, np.nan, 85, 150, 78, 92, np.nan, 60, -5, 90],
    # 学分：含重复项（如 3.0 重复）、空值
    "Credit": [3.0, 2.5, np.nan, 3.0, 4.0, 2.0, 3.0, 1.5, 2.5, 3.0],
    # 日期：含错误格式（非日期字符串）、空值
    "Date": ["2023-01-01", "invalid", "2023-01-03", "2023-01-04",
             np.nan, "2023-01-06", "2023-01-07", "bad_date", "2023-01-09", "2023-01-01"]
}

# 转为 DataFrame
df = pd.DataFrame(data)
# 手动添加重复行（第 0 行与第 9 行内容一样，制造重复项）
df.loc[10] = df.loc[0]

# 保存为 CSV 文件
df.to_csv('my_data.csv', index=False, encoding='utf-8')
print("数据已成功保存到 my_data.csv 文件")

print("\n含脏数据的 DataFrame：")
print(df)
print("\n各列数据类型：")
print(df.dtypes)