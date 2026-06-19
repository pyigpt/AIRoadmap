#先生成data.json文件
import pandas as pd
data=pd.read_json("data.json")
print(data)#展示部分
print(data.to_string())#完全展示
my_data = {
    "姓名": ["张三", "李四", "王五", "赵六", "孙七", "周八"],
    "语文": [85, 92, 78, 88, 95, 76],
    "数学": [90, 87, 95, 76, 89, 92],
    "英语": [88, 90, 85, 92, 80, 87],
    "总分": [263, 269, 258, 256, 264, 255]
}
print(pd.DataFrame(my_data))