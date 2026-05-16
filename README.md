# Claude Camp W2 练习 —— Python 字典

本仓库是 Claude Camp 第二周的课后练习，主题为 **Python 字典（dict）**的综合应用。

---

## 练习内容

### 练习 1：学员花名册管理器 `exercise1_roster.py`
用字典存储学员姓名、年龄和成绩，实现**增加**、**删除**、**更新成绩**、**查看全部**和**找出最高分学员**等操作。

### 练习 2：词频统计器 `exercise2_word_count.py`
对一段英文文本进行**词频统计**，用 `dict.get()` 累计计数，输出频率最高的 N 个词并可视化显示。

### 练习 3：商品库存管理系统 `exercise3_inventory.py`
用**嵌套字典**管理商品（名称、单价、库存、单位），支持进货、出货、库存预警和总价值计算。

### 练习 4：成绩册分析器 `exercise4_gradebook.py`
存储多名学员多科目成绩，计算平均分、字母等级、科目统计，并生成**班级排名**。

---

## 如何运行

确保已安装 Python 3.x，在终端进入项目目录后执行：

```bash
python exercise1_roster.py
python exercise2_word_count.py
python exercise3_inventory.py
python exercise4_gradebook.py
```

每个文件均可独立运行，无需额外依赖。

---

## 主要知识点

| 知识点 | 涉及练习 |
|--------|---------|
| 字典的增删改查 | 练习 1、3 |
| `dict.get()` 默认值 | 练习 2 |
| 嵌套字典 | 练习 3、4 |
| 字典遍历 `.items()` | 全部 |
| `max()` / `min()` + `key` 参数 | 练习 1、4 |
| 字典推导式 | 练习 4 |
