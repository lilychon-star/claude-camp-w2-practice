# 练习 4：成绩册分析器
# 用字典存储多科目成绩，计算统计数据并生成成绩报告

gradebook = {
    "Alice": {"数学": 95, "英语": 88, "Python": 97, "物理": 82},
    "Bob":   {"数学": 72, "英语": 91, "Python": 85, "物理": 68},
    "Carol": {"数学": 88, "英语": 76, "Python": 92, "物理": 95},
    "David": {"数学": 60, "英语": 55, "Python": 70, "物理": 58},
    "Eve":   {"数学": 98, "英语": 94, "Python": 89, "物理": 91},
}


def average(scores):
    return sum(scores) / len(scores) if scores else 0


def grade_letter(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def student_report(name):
    if name not in gradebook:
        print(f"找不到学员：{name}")
        return
    scores = gradebook[name]
    avg = average(list(scores.values()))
    print(f"\n{name} 的成绩报告：")
    for subject, score in scores.items():
        print(f"  {subject:<8} {score:>3} 分")
    print(f"  平均分：{avg:.1f}  等级：{grade_letter(avg)}")
    best = max(scores, key=scores.get)
    worst = min(scores, key=scores.get)
    print(f"  最强科目：{best}（{scores[best]}），最弱科目：{worst}（{scores[worst]}）")


def subject_stats(subject):
    scores = {name: s[subject] for name, s in gradebook.items() if subject in s}
    if not scores:
        print(f"科目 '{subject}' 不存在")
        return
    avg = average(list(scores.values()))
    top = max(scores, key=scores.get)
    low = min(scores, key=scores.get)
    print(f"\n{subject} 科目统计：平均 {avg:.1f}，最高 {scores[top]}（{top}），最低 {scores[low]}（{low}）")


def class_ranking():
    ranking = sorted(
        gradebook.items(),
        key=lambda x: average(list(x[1].values())),
        reverse=True
    )
    print("\n--- 班级排名 ---")
    for i, (name, scores) in enumerate(ranking, 1):
        avg = average(list(scores.values()))
        print(f"  {i}. {name:<8} 平均 {avg:.1f}  {grade_letter(avg)}")


if __name__ == "__main__":
    student_report("Alice")
    student_report("David")
    subject_stats("Python")
    subject_stats("物理")
    class_ranking()
