# 练习 1：学员花名册管理器
# 使用字典存储学员信息，实现增删查改操作

roster = {}


def add_student(name, age, score):
    roster[name] = {"age": age, "score": score}
    print(f"已添加学员：{name}")


def remove_student(name):
    if name in roster:
        del roster[name]
        print(f"已删除学员：{name}")
    else:
        print(f"学员 {name} 不存在")


def update_score(name, new_score):
    if name in roster:
        roster[name]["score"] = new_score
        print(f"{name} 的成绩已更新为 {new_score}")
    else:
        print(f"学员 {name} 不存在")


def show_all():
    if not roster:
        print("花名册为空")
        return
    print("\n--- 当前花名册 ---")
    for name, info in roster.items():
        print(f"  {name}：年龄 {info['age']}，成绩 {info['score']}")
    print(f"共 {len(roster)} 名学员\n")


def find_top_student():
    if not roster:
        print("花名册为空")
        return
    top = max(roster, key=lambda n: roster[n]["score"])
    print(f"成绩最高：{top}，{roster[top]['score']} 分")


if __name__ == "__main__":
    add_student("Alice", 20, 92)
    add_student("Bob", 22, 85)
    add_student("Carol", 21, 97)
    add_student("David", 23, 78)

    show_all()
    update_score("Bob", 90)
    remove_student("David")
    show_all()
    find_top_student()
