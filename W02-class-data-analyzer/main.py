students = [
    {"name": "小明", "math": 72, "english": 85, "chinese": 78},
    {"name": "小華", "math": 95, "english": 88, "chinese": 92},
    {"name": "小美", "math": 65, "english": 76, "chinese": 82},
    {"name": "小強", "math": 88, "english": 90, "chinese": 85},
    {"name": "小芳", "math": 91, "english": 82, "chinese": 89},
    {"name": "小傑", "math": 58, "english": 70, "chinese": 65},
    {"name": "小玲", "math": 76, "english": 93, "chinese": 88},
    {"name": "小宇", "math": 83, "english": 79, "chinese": 75},
    {"name": "小婷", "math": 69, "english": 84, "chinese": 91},
    {"name": "小豪", "math": 100, "english": 95, "chinese": 96},
]

print("=== 全班學生資料 ===")

for s in students:
    print(s["name"], s["chinese"], s["english"], s["math"])
print("\n=== 全班三科平均 ===")

chinese_avg = sum(s["chinese"] for s in students) / len(students)
english_avg = sum(s["english"] for s in students) / len(students)
math_avg = sum(s["math"] for s in students) / len(students)

print("國文平均：", round(chinese_avg, 1))
print("英文平均：", round(english_avg, 1))
print("數學平均：", round(math_avg, 1))
print("\n=== 數學 80 分以上的學生 ===")

for s in students:
    if s["math"] >= 80:
        print(s["name"], s["math"])
print("\n=== 三科平均最高的學生 ===")

for s in students:
    s["average"] = (s["chinese"] + s["english"] + s["math"]) / 3

top_student = max(students, key=lambda s: s["average"])

print("姓名：", top_student["name"])
print("三科平均：", round(top_student["average"], 1))
print("\n=== 三科都及格的學生 ===")

for s in students:
    if s["chinese"] >= 60 and s["english"] >= 60 and s["math"] >= 60:
        print(s["name"])
print("\n=== 數學成績最高的學生 ===")

max_math_student = students[0]

for s in students:
    if s["math"] > max_math_student["math"]:
        max_math_student = s

print("姓名：", max_math_student["name"])
print("數學成績：", max_math_student["math"])
