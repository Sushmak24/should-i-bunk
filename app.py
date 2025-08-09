import streamlit as st
import streamlit as st

# Attractive title
st.markdown(
    """
    <h1 style='text-align: center;
               font-size: 60px;
               font-weight: bold;
               background: linear-gradient(90deg, #ff00ff, #00ffff);
               -webkit-background-clip: text;
               -webkit-text-fill-color: transparent;
               font-family: Arial, sans-serif;'>
        Should I Bunk
    </h1>
    """,
    unsafe_allow_html=True
)

# Your other Streamlit code starts here
st.write("Welcome to the app!")

import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# ------------------ Page & Style ------------------ #
st.set_page_config(page_title="Should I Bunk?", layout="centered")

custom_css = """
    <style>
    /* Hide Streamlit default header/footer */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    /* Custom scrollable dropdown scrollbar */
    div[data-baseweb="select"] > div {
        max-height: 200px;
        overflow-y: auto;
    }
    ::-webkit-scrollbar {
        width: 8px;
    }
    ::-webkit-scrollbar-thumb {
        background: #4CAF50;
        border-radius: 10px;
    }
    ::-webkit-scrollbar-track {
        background: #f0f0f0;
    }
    </style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# ------------------ Data Preparation ------------------ #
df = pd.read_csv("attendance.csv")
df['Attendance_Status_Clean'] = df['Attendance_Status'].str.strip().str.lower()

present_statuses = ['present', 'late']
leave_statuses = ['excused', 'left early']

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

# ------------------ Model Training ------------------ #
X = attendance_summary[["Effective_Attendance%", "Total_Classes", "Classes_Present", "Leaves_Taken"]]
y = attendance_summary["Should_Bunk"]

model = DecisionTreeClassifier()
model.fit(X, y)

# ------------------ UI ------------------ #
#st.markdown("<h1 style='text-align:center; color:#4CAF50;'>🎓 Should I Bunk?</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray;'>A smart assistant to guide your attendance decisions</p>", unsafe_allow_html=True)
st.markdown("---")

st.subheader("📥 Your Attendance Info")

# ✅ Use scrollable dropdowns instead of sliders
total_classes = st.selectbox("📚 Total Classes", options=list(range(0, 101)))
classes_present = st.selectbox("✅ Classes Attended", options=list(range(0, total_classes + 1)))
leaves_taken = st.selectbox("📝 Leaves Taken (Excused/Left Early)", options=list(range(0, total_classes - classes_present + 1)))

# 🔘 Predict
if st.button("🔍 Check My Prediction"):
    effective_total = total_classes - leaves_taken
    if effective_total <= 0:
        st.error("❗ Leaves cannot exceed total classes.")
    else:
        attendance_percent = (classes_present / effective_total) * 100
        prediction = model.predict([[attendance_percent, total_classes, classes_present, leaves_taken]])
        
        st.markdown(f"<h4>📊 Your Effective Attendance: <span style='color:#2196F3'>{attendance_percent:.2f}%</span></h4>", unsafe_allow_html=True)
        
        if prediction[0] == "Yes":
         st.success("✅ You're currently safe to skip a class.")

         st.markdown("""
         <blockquote style='color: #444; font-style: italic; border-left: 4px solid #4CAF50; padding-left: 10px;'>
         “Balance is not better time management, but better boundary management.”<br>— Betsy Jacobson
         </blockquote>
         """, unsafe_allow_html=True)

        else:
            st.warning("⚠️ You are below the safe attendance threshold (75%). Don't skip!")

            st.markdown("""
            <blockquote style='color: #555; font-style: italic; border-left: 4px solid #FF4B4B; padding-left: 10px;'>
            “Success is the sum of small efforts, repeated day in and day out.”<br>— Robert Collier
            </blockquote>
            """, unsafe_allow_html=True)


# Footer
st.markdown("---")
st.markdown("<p style='text-align:center; font-size:13px; color:#999;'>Built with ❤️ using Streamlit</p>", unsafe_allow_html=True)
