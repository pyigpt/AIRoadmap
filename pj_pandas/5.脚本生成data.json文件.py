import json
import random
import os
from datetime import datetime, timedelta


def generate_user_data(num_users=5):
    """生成模拟用户数据"""
    users = []
    for i in range(num_users):
        user_id = f"user_{i + 1:03d}"
        name = f"用户{i + 1}"
        age = random.randint(18, 65)
        gender = random.choice(["男", "女"])
        email = f"{name.lower()}@example.com"

        # 生成注册日期 (近一年)
        days_ago = random.randint(0, 365)
        registration_date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")

        # 生成随机消费记录
        num_purchases = random.randint(0, 10)
        purchases = []
        for _ in range(num_purchases):
            purchase_date = (datetime.now() - timedelta(days=random.randint(0, days_ago))).strftime("%Y-%m-%d")
            amount = round(random.uniform(10, 1000), 2)
            product = random.choice(["电子产品", "服装", "食品", "书籍", "家居"])
            purchases.append({
                "date": purchase_date,
                "amount": amount,
                "product_category": product
            })

        user = {
            "id": user_id,
            "name": name,
            "age": age,
            "gender": gender,
            "email": email,
            "registration_date": registration_date,
            "is_active": random.choice([True, False]),
            "purchases": purchases
        }
        users.append(user)

    return users


def save_to_json(data, filename="data.json", indent=2):
    """将数据保存为 JSON 文件"""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=indent)
        print(f"已成功生成 JSON 文件: {os.path.abspath(filename)}")
        print(f"数据包含 {len(data)} 个用户记录")
    except Exception as e:
        print(f"保存文件时出错: {e}")


if __name__ == "__main__":
    # 生成 5 个用户的示例数据
    user_data = generate_user_data(num_users=5)
    # 保存为 JSON 文件
    save_to_json(user_data)