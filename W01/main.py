# W01｜Class Score Analyzer

scores = [
    78,
    92,
    65,
    88,
    73,
    95,
    81,
    69,
    84,
    90,
    86,
    77,
    93,
    58,
    100,
    72,
    89,
    64,
    91,
    80,
]

# 基本成績分析
total = len(scores)
highest = max(scores)
lowest = min(scores)
average = sum(scores) / total

# 排序與前三名
ranking = sorted(scores, reverse=True)
top_three = ranking[:3]

# 計算及格人數（60 分以上）
passed = [score for score in scores if score >= 60]

# 挑戰一：找出高於平均的成績
above_average = [score for score in scores if score > average]

# 挑戰二：建立由高到低的排行榜
print("=== Class Score Analyzer ===")
print("資料筆數：", total)
print("最高分：", highest)
print("最低分：", lowest)
print("平均分數：", round(average, 1))
print("前三名：", top_three)
print("及格人數：", len(passed))

print("\n=== 高於平均的成績 ===")
print(above_average)

print("\n=== 成績排行榜 ===")
print(ranking)
