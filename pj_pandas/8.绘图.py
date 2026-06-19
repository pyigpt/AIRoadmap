import sys
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("data1.csv")
df.plot()#条形图
df.plot(kind = 'scatter', x = 'Duration', y = 'Calories')#散点图
plt.show()