# 练习 2：词频统计器
# 用字典统计一段文本中每个单词出现的次数，并找出最高频词

def count_words(text):
    words = text.lower().split()
    # 去掉标点
    cleaned = []
    for word in words:
        word = word.strip(".,!?;:\"'")
        if word:
            cleaned.append(word)

    freq = {}
    for word in cleaned:
        freq[word] = freq.get(word, 0) + 1
    return freq


def top_n_words(freq, n=5):
    sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    print(f"\n--- 出现频率最高的 {n} 个词 ---")
    for word, count in sorted_words[:n]:
        bar = "█" * count
        print(f"  {word:<15} {count:>3} 次  {bar}")


def show_stats(freq):
    total = sum(freq.values())
    unique = len(freq)
    print(f"\n总词数：{total}，不重复词数：{unique}")


if __name__ == "__main__":
    sample = """
    To be or not to be that is the question
    Whether tis nobler in the mind to suffer
    The slings and arrows of outrageous fortune
    Or to take arms against a sea of troubles
    And by opposing end them to die to sleep
    """

    freq = count_words(sample)
    show_stats(freq)
    top_n_words(freq, n=5)

    print("\n--- 查询单词 ---")
    for word in ["to", "the", "python"]:
        count = freq.get(word, 0)
        print(f"  '{word}' 出现了 {count} 次")
