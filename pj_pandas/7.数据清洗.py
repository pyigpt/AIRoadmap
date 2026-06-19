#先用脚本生成错误数据
import pandas as pd
import numpy as np
df=pd.read_csv("my_data.csv")
print(df)
#print(df.dropna().to_string())#返回没有空单元格的数据
#df.dropna(inplace=True)可以改变原本的数据
#df.fillna(22222222,inplace=True)#可以将空的数据改成22222222
#print(df)
#改单独行列空的数据
#df["Course"].fillna(222,inplace=True)
#还可以用平均值替换
x=df["Score"].mean()#平均值
y=df["Score"].median()#中位数
z=df["Score"].mode()[0]#众数
df["Score"]=df["Score"].fillna(x)#pandas3.0上面那种传参要淘汰了
#print(df)
#把无效日期格式改成有效
#先替换无效值为空值
invalid_dates = ['invalid', 'bad_date']
df['Date'] = df['Date'].replace(invalid_dates, np.nan)
df['Date'] = pd.to_datetime(df['Date'])
#print(df)
#df.dropna(subset=['Date'], inplace = True)#删除date为空的行
#替换无效格式
df.loc[1,"Course"]="Math"
#print(df)
#改分数
for x in df.index:
    if df.loc[x,"Score"]>100:
        df.loc[x,"Score"]=100
#print(df)
#删除Date=NaT的行
for x in df.index:
    if pd.isna(df.loc[x,"Date"]):
        df.drop(x,inplace=True)
print(df)
#删除重复项，为每个重复项返回True
print(df.duplicated())
df.drop_duplicates(inplace = True)#去除
print(df)