import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Student Performance Analytics", layout="wide")
st.title("Student Academic Performance Analytics Dashboard")

# Sidebar: Upload Custom CSV
st.sidebar.header("Data Input")
uploaded_file = st.sidebar.file_uploader("Upload your own CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("Custom CSV loaded!")
else:
    df = pd.read_csv('students.csv')
    st.sidebar.info("Using default students.csv")

# Calculations
df['Total'] = df['Maths'] + df['Physics'] + df['CS']
df['Average'] = (df['Total'] / 3).round(2)

def assign_grade(avg):
    if avg >= 90: return 'A+'
    elif avg >= 80: return 'A'
    elif avg >= 70: return 'B'
    elif avg >= 50: return 'C'
    else: return 'F'

df['Grade'] = df['Average'].apply(assign_grade)
df['Status'] = df['Average'].apply(lambda x: 'Pass' if x >= 50 else 'Fail')

# Sidebar Filter
st.sidebar.header("Filter Options")
selected_dept = st.sidebar.multiselect(
    "Select Department",
    options=df['Department'].unique(),
    default=df['Department'].unique()
)

filtered_df = df[df['Department'].isin(selected_dept)]

# Key Metrics (KPI Cards)
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Students", len(filtered_df))
col2.metric("Class Average", f"{filtered_df['Average'].mean():.2f}" if not filtered_df.empty else "0")
col3.metric("Pass Percentage", f"{(filtered_df['Status'] == 'Pass').mean() * 100:.1f}%" if not filtered_df.empty else "0%")
top_student = filtered_df.loc[filtered_df['Total'].idxmax(), 'Name'] if not filtered_df.empty else "N/A"
col4.metric("Top Performer", top_student)

st.divider()

# Charts Section
c1, c2 = st.columns(2)

with c1:
    st.subheader("Student Average Marks")
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    sns.barplot(x='Name', y='Average', data=filtered_df, hue='Department', dodge=False, ax=ax1)
    plt.xticks(rotation=30)
    st.pyplot(fig1)

with c2:
    st.subheader("Study Hours vs Average Marks")
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    sns.scatterplot(x='Study_Hours', y='Average', hue='Status', s=100, data=filtered_df, ax=ax2)
    st.pyplot(fig2)

st.divider()

# Heatmap & Data Table
c3, c4 = st.columns([1, 1.2])

with c3:
    st.subheader("Correlation Heatmap")
    fig3, ax3 = plt.subplots(figsize=(5, 4))
    corr = filtered_df[['Maths', 'Physics', 'CS', 'Attendance', 'Study_Hours', 'Average']].corr()
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', ax=ax3)
    st.pyplot(fig3)

with c4:
    st.subheader("Processed Student Report")
    st.dataframe(filtered_df, use_container_width=True)
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Report CSV",
        data=csv,
        file_name='student_report.csv',
        mime='text/csv',
    )