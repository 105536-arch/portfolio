import streamlit as st
import pandas as pd

# 網頁設定
st.set_page_config(page_title="學生學習表現儀表板", page_icon="📊", layout="wide")

# 標題
st.title("📊 學生學習表現儀表板")
st.write("透過互動式儀表板，分析學生各科成績表現。")

# 建立學生資料
data = {
    "name": [
        "小安",
        "小華",
        "小美",
        "小傑",
        "小琳",
        "小宇",
        "小晴",
        "小豪",
        "小君",
        "小恩",
        "小哲",
        "小涵",
    ],
    "class_name": [
        "101",
        "101",
        "101",
        "101",
        "102",
        "102",
        "102",
        "102",
        "101",
        "102",
        "101",
        "102",
    ],
    "Chinese": [85, 72, 91, 58, 77, 88, 69, 95, 62, 81, 74, 90],
    "English": [78, 55, 93, 66, 82, 71, 59, 88, 73, 96, 64, 84],
    "Math": [92, 48, 76, 65, 83, 57, 94, 72, 61, 89, 54, 80],
}

df = pd.DataFrame(data)

# 側邊欄篩選
st.sidebar.header("資料篩選")

class_option = st.sidebar.selectbox("選擇班級", ["全部", "101", "102"])

subject_option = st.sidebar.selectbox("選擇科目", ["國文", "英文", "數學"])

# 科目名稱對應資料欄位
subject_map = {"國文": "Chinese", "英文": "English", "數學": "Math"}

selected_subject = subject_map[subject_option]

# 篩選資料
if class_option == "全部":
    filtered_df = df.copy()
else:
    filtered_df = df[df["class_name"] == class_option]

# 計算統計資料
student_count = len(filtered_df)

if student_count > 0:
    average_score = filtered_df[selected_subject].mean()
    max_score = filtered_df[selected_subject].max()
    min_score = filtered_df[selected_subject].min()
    pass_count = (filtered_df[selected_subject] >= 60).sum()
else:
    average_score = 0
    max_score = 0
    min_score = 0
    pass_count = 0

# 顯示四項統計指標
st.subheader("📌 成績統計")

col1, col2, col3, col4 = st.columns(4)

col1.metric("學生人數", f"{student_count} 人")
col2.metric("平均分數", f"{average_score:.1f} 分")
col3.metric("最高分", f"{max_score} 分")
col4.metric("最低分", f"{min_score} 分")

st.metric("及格人數", f"{pass_count} 人")

st.divider()

# 科目平均成績
st.subheader("📈 各科平均成績")

subject_average = filtered_df[["Chinese", "English", "Math"]].mean()

subject_average.index = ["國文", "英文", "數學"]

st.bar_chart(subject_average)

# 分數區間統計
st.subheader(f"📊 {subject_option}成績分布")

bins = [-1, 59, 69, 79, 89, 100]
labels = ["未滿60", "60-69", "70-79", "80-89", "90-100"]

score_groups = pd.cut(filtered_df[selected_subject], bins=bins, labels=labels)

score_counts = score_groups.value_counts(sort=False)

st.bar_chart(score_counts)

# 班級平均比較
st.subheader(f"🏫 101班與102班的{subject_option}平均比較")

class_average = df.groupby("class_name")[selected_subject].mean()
class_average.index = [f"{name}班" for name in class_average.index]

st.bar_chart(class_average)

# 顯示詳細資料
st.subheader("📋 學生詳細成績")

display_df = filtered_df.rename(
    columns={
        "name": "姓名",
        "class_name": "班級",
        "Chinese": "國文",
        "English": "英文",
        "Math": "數學",
    }
)

st.dataframe(display_df, use_container_width=True)

# 頁尾
st.caption("W11｜Data Dashboard - Student Performance Dashboard")
