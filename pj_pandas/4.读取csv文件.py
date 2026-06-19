import pandas as pd
data=pd.read_csv("data.csv")
print(data)
print(data.to_string())#展示所有文件
#检查系统最大行数，大于六十，就省略表示
print(pd.options.display.max_rows)
#可以修改最大行数
#pd.options.display.max_rows=9999