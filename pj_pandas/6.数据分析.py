import pandas as pd
data=pd.read_csv("data.csv")
print(data.head(10))#前十行
print(data.head())#前五行
print(data.tail())#后五行
print(data.info())#有关信息数据集
