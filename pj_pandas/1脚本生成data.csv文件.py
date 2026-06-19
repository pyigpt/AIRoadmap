import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def generate_demo_data(file_path='data.csv', n_rows=100):
    """生成示例 CSV 数据文件"""
    # 设置随机种子以确保结果可重现
    np.random.seed(42)

    # 生成 ID
    user_ids = [f'user_{i:03d}' for i in range(1, n_rows + 1)]

    # 生成姓名
    first_names = ['张', '王', '李', '赵', '刘', '陈', '杨', '黄', '周', '吴']
    last_names = ['伟', '芳', '娜', '秀英', '敏', '静', '强', '磊', '军', '洋']
    names = [np.random.choice(first_names) + np.random.choice(last_names) for _ in range(n_rows)]

    # 生成年龄 (18-70岁)
    ages = np.random.randint(18, 71, n_rows)

    # 生成性别
    genders = np.random.choice(['男', '女'], n_rows)

    # 生成城市
    cities = ['北京', '上海', '广州', '深圳', '杭州', '成都', '武汉', '南京', '重庆', '西安']
    user_cities = np.random.choice(cities, n_rows)

    # 生成注册日期 (近一年)
    start_date = datetime.now() - timedelta(days=365)
    registration_dates = [
        (start_date + timedelta(days=np.random.randint(0, 366))).strftime('%Y-%m-%d')
        for _ in range(n_rows)
    ]

    # 生成消费金额 (0-1000元，正态分布)
    amounts = np.clip(np.random.normal(300, 200, n_rows), 0, 1000).round(2)

    # 创建 DataFrame
    df = pd.DataFrame({
        '用户ID': user_ids,
        '姓名': names,
        '年龄': ages,
        '性别': genders,
        '城市': user_cities,
        '注册日期': registration_dates,
        '消费金额(元)': amounts
    })

    # 保存为 CSV 文件
    df.to_csv(file_path, index=False, encoding='utf-8-sig')
    print(f"已成功生成数据文件: {file_path}")
    print(f"数据包含 {n_rows} 行，包含字段: {', '.join(df.columns)}")
    return df


if __name__ == "__main__":
    # 生成 100 条示例数据
    generate_demo_data()