import pandas as pd#导入包简称pd
df=pd.read_csv('data.csv')#先用脚本生成样本文件
print(df.to_string())# DataFrame的内容转换为一个格式化字符串输出
#创建DataFrame表格
my_data={
    "cars":["xiaomi","BMW","dazhong"],
    "passing":[4,5,4],
    "country":["US","USA","CH"]
}
print(pd.DataFrame(my_data))#输出表格
print(pd.__version__)#检查pandas版本
