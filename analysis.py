import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the CSV data
df = pd.read_csv('students.csv')

# 2. Data Calculation (Total, Average, Grade, Result)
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

# 3. Print Key Insights in Terminal
print("=== STUDENT PERFORMANCE SUMMARY ===")
print(df[['Name', 'Department', 'Total', 'Average', 'Grade', 'Status']])

print("\n=== KEY INSIGHTS ===")
print(f"Total Students: {len(df)}")
print(f"Class Average Score: {df['Average'].mean():.2f}")
print(f"Pass Percentage: {(df['Status'] == 'Pass').mean() * 100:.1f}%")
print(f"Top Performer: {df.loc[df['Total'].idxmax(), 'Name']} ({df['Total'].max()} marks)")
print(f"Average by Department:\n{df.groupby('Department')['Average'].mean().round(2)}")

# Save processed report to a new CSV
df.to_csv('student_report.csv', index=False)
print("\nUpdated report saved as 'student_report.csv'!")

# 4. Data Visualizations
sns.set_theme(style="whitegrid")

# Chart 1: Bar Chart - Student Average Marks
plt.figure(figsize=(10, 5))
sns.barplot(x='Name', y='Average', data=df, hue='Department', dodge=False)
plt.title('Student Average Marks Comparison')
plt.ylabel('Average Score')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('student_averages.png')
plt.show()

# Chart 2: Scatter Plot - Study Hours vs Average Marks
plt.figure(figsize=(8, 5))
sns.scatterplot(x='Study_Hours', y='Average', hue='Status', s=100, data=df)
plt.title('Impact of Study Hours on Academic Performance')
plt.xlabel('Study Hours per Day')
plt.ylabel('Average Score')
plt.tight_layout()
plt.savefig('study_hours_vs_marks.png')
plt.show()

# Chart 3: Correlation Heatmap
plt.figure(figsize=(7, 5))
corr = df[['Maths', 'Physics', 'CS', 'Attendance', 'Study_Hours', 'Average']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Between Attendance, Study Hours & Marks')
plt.tight_layout()
plt.savefig('correlation_heatmap.png')
plt.show()