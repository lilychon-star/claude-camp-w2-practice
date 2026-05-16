# 练习 3：商品库存管理系统
# 用嵌套字典管理商品库存，支持进货、出货、库存预警

inventory = {
    "苹果": {"price": 5.5, "stock": 100, "unit": "斤"},
    "香蕉": {"price": 3.0, "stock": 80,  "unit": "斤"},
    "橙子": {"price": 6.0, "stock": 50,  "unit": "斤"},
}

LOW_STOCK_THRESHOLD = 20


def restock(item, amount):
    if item not in inventory:
        print(f"商品 '{item}' 不存在，请先添加")
        return
    inventory[item]["stock"] += amount
    print(f"{item} 进货 {amount} {inventory[item]['unit']}，当前库存：{inventory[item]['stock']}")


def sell(item, amount):
    if item not in inventory:
        print(f"商品 '{item}' 不存在")
        return
    if inventory[item]["stock"] < amount:
        print(f"{item} 库存不足（当前 {inventory[item]['stock']}，需要 {amount}）")
        return
    inventory[item]["stock"] -= amount
    total = amount * inventory[item]["price"]
    print(f"售出 {item} {amount} {inventory[item]['unit']}，金额 ¥{total:.2f}")
    if inventory[item]["stock"] < LOW_STOCK_THRESHOLD:
        print(f"  ⚠ 库存预警：{item} 仅剩 {inventory[item]['stock']} {inventory[item]['unit']}")


def add_item(name, price, stock, unit="个"):
    inventory[name] = {"price": price, "stock": stock, "unit": unit}
    print(f"已添加商品：{name}，单价 ¥{price}，初始库存 {stock} {unit}")


def show_inventory():
    print("\n--- 当前库存 ---")
    for name, info in inventory.items():
        status = " ⚠低库存" if info["stock"] < LOW_STOCK_THRESHOLD else ""
        print(f"  {name:<8} 单价 ¥{info['price']:<6} 库存 {info['stock']:>4} {info['unit']}{status}")
    total_value = sum(v["price"] * v["stock"] for v in inventory.values())
    print(f"库存总价值：¥{total_value:.2f}\n")


if __name__ == "__main__":
    show_inventory()
    sell("苹果", 90)
    sell("香蕉", 75)
    restock("香蕉", 100)
    add_item("葡萄", 12.0, 30, "斤")
    sell("葡萄", 28)
    show_inventory()
