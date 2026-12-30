# Student Academic Performance Analytics Dashboard

An interactive data analytics web application built with **Python**, **Pandas**, **Matplotlib**, **Seaborn**, and **Streamlit** to analyze student academic performance from CSV datasets.

## Features
- **Automated Calculations:** Computes Total marks, Average score, Grade (`A+` to `F`), and Pass/Fail status automatically.
- **Interactive KPI Cards:** Displays Total Students, Class Average, Pass Percentage, and Top Performer.
- **Department Filtering:** Filter analytics dynamically by department (`AI&DS`, `CSE`, `ECE`, etc.) using the sidebar.
- **Data Visualizations:**
  - Student Average Marks Bar Chart
  - Study Hours vs Average Marks Scatter Plot
  - Correlation Heatmap (Marks, Attendance, Study Hours, Average)
- **Custom CSV Upload:** Upload any student CSV file directly from the sidebar to analyze new data.
- **Export Report:** Download the processed report as `student_report.csv` with one click.

## Tech Stack
- **Language:** Python
- **Data Processing:** Pandas
- **Visualization:** Matplotlib, Seaborn
- **Web Framework:** Streamlit

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt