#数据帧是一个二维数据结构
import pandas as pd
a={
    "a":[1,2,3,4,5],
    "b":[33,44,55,66,77]
}
#讲数据保存到DataFrame里面
df=pd.DataFrame(a)
print(df)
print(df.loc[0])#返回第一行
print(df.loc[[0,1,2]])# 前三行
df1=pd.DataFrame(a,index=["day1","day2","day3","day4","day5"])
print(df1)
#也可以将文件加载到数据帧里面