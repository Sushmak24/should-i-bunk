import streamlit as st
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Load attendance.csv
df = pd.read_csv("attendance.csv")
df['Attendance_Status_Clean'] = df['Attendance_Status'].str.strip().str.lower()

# Categories
present_statuses = ['present', 'late']
leave_statuses = ['excused', 'left early']
absent_statuses = ['absnt']

# Summarize attendance
attendance_summary = df.groupby('Student_ID').agg(
    Total_Classes=('Attendance_Status_Clean', 'count'),
    Classes_Present=('Attendance_Status_Clean', lambda x: x.isin(present_statuses).sum()),
    Leaves_Taken=('Attendance_Status_Clean', lambda x: x.isin(leave_statuses).sum())
)

attendance_summary['Leaves_Taken'] = attendance_summary['Leaves_Taken'].fillna(0)
attendance_summary['Effective_Total'] = attendance_summary['Total_Classes'] - attendance_summary['Leaves_Taken']
attendance_summary['Effective_Attendance%'] = (
    attendance_summary['Classes_Present'] / attendance_summary['Effective_Total']
) * 100
attendance_summary['Should_Bunk'] = attendance_summary['Effective_Attendance%'].apply(
    lambda x: 'No' if x < 75 else 'Yes'
)

# Train model
X = attendance_summary[["Effective_Attendance%", "Total_Classes", "Classes_Present", "Leaves_Taken"]]
y = attendance_summary["Should_Bunk"]

model = DecisionTreeClassifier()
model.fit(X, y)

# Streamlit UI
st.title("🎓 Should I Bunk? - Student Attendance Advisor")

st.sidebar.header("📥 Your Attendance Info")
total_classes = st.sidebar.number_input("Total Classes", min_value=1, step=1)
classes_present = st.sidebar.number_input("Classes Attended", min_value=0, step=1)
leaves_taken = st.sidebar.number_input("Leaves Taken (Excused/Left Early)", min_value=0, step=1)

if st.sidebar.button("Check Prediction"):
    effective_total = total_classes - leaves_taken
    if effective_total <= 0:
        st.error("Leaves cannot exceed total classes.")
    else:
        attendance_percent = (classes_present / effective_total) * 100
        prediction = model.predict([[attendance_percent, total_classes, classes_present, leaves_taken]])
        st.subheader(f"✅ Your Attendance: **{attendance_percent:.2f}%**")
        if prediction[0] == "Yes":
            st.success("🎉 You can bunk the next class!")
        else:
            st.warning("🚫 Don't bunk! You're below 75%.")

# Optional: Faculty section
with st.expander("📊 View Class Attendance Summary"):
    st.dataframe(attendance_summary.reset_index())

with st.expander("⚠️ Students Below 75%"):
    low_attendance = attendance_summary[attendance_summary['Effective_Attendance%'] < 75]
    st.dataframe(low_attendance.reset_index())
