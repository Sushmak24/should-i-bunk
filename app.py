import streamlit as st
import pandas as pd
import random

# ----- Custom CSS for SHINING Headings -----
st.markdown("""
    <style>
        .shine {
            font-size: 48px;
            font-weight: 800;
            text-align: center;
            color: #a259f7;
            margin-bottom: 0px;
            text-shadow: 0 0 10px #a259f7, 0 0 20px #a259f7, 0 0 40px #1dcaff, 0 0 80px #1dcaff;
        }
        .shine-secondary {
            font-size: 32px;
            font-weight: 700;
            text-align: center;
            color: #fff;
            margin-bottom: 30px;
            text-shadow: 0 0 10px #1dcaff, 0 0 20px #a259f7;
        }
        .result {
            font-size:20px;
            font-weight:600;
            margin-top:15px;
        }
    </style>
""", unsafe_allow_html=True)

# ----- Shining Headings -----
st.markdown('<div class="shine">Should I Bunk?</div>', unsafe_allow_html=True)
st.markdown('<div class="shine-secondary">Attendance Assistant</div>', unsafe_allow_html=True)


# ----- Description -----
st.write("A smart assistant to guide your attendance decisions")
st.write("")  # Just for space

# ----- Attendance Info -----
with st.expander("ℹ️ Your Attendance Info"):
    total_classes = st.number_input("Total Classes", min_value=0, value=0)
    classes_attended = st.number_input("Classes Attended", min_value=0, value=0)
    leaves_taken = st.number_input("Leaves Taken (Excused/Left Early)", min_value=0, value=0)

# ----- Attendance Calculations -----
if total_classes > 0:
    attendance_pct = (classes_attended / total_classes) * 100
else:
    attendance_pct = 0

# ----- Progress Bar and Slider -----
st.markdown("### Attendance Progress")
st.progress(attendance_pct / 100)

st.markdown(f'**Attendance Percentage:** {attendance_pct:.1f}%')

required_pct = st.slider('Enter required minimum attendance (%)', 0, 100, 75)

# ----- Prediction/Advice Button -----
if st.button('🔍 Check My Prediction'):
    if total_classes == 0:
        st.markdown('<div class="result">❗ Please enter valid number of classes.</div>', unsafe_allow_html=True)
    elif attendance_pct < required_pct:
        st.markdown('<div class="result">⚠️ You should not bunk! Your attendance is below required threshold.</div>', unsafe_allow_html=True)
    elif attendance_pct >= required_pct + 10:
        st.markdown('<div class="result">🎉 You are safe to bunk! Relax!</div>', unsafe_allow_html=True)
        st.balloons()
    else:
        st.markdown('<div class="result">🙂 Attend today if possible. You\'re close to the required percentage.</div>', unsafe_allow_html=True)

# ----- Attendance Forecast -----
if total_classes > 0 and required_pct > 0:
    max_bunks_left = int(
        (classes_attended - required_pct/100 * total_classes)
        / (required_pct/100)
    )
    if max_bunks_left < 0:
        max_bunks_left = 0
    st.info(f"You can safely bunk approximately {max_bunks_left} more classes and remain above {required_pct}% attendance.")

# ----- Motivational Messages -----
messages = [
    "Keep it up! You're on track.",
    "Do your best—bunk responsibly 🙂",
    "Balance is key—don't risk it!",
    "Great going! 🎉",
    "Every bunk counts—use them wisely!"
]

if st.button("Get Motivation"):
    st.success(random.choice(messages))

# ----- Download Attendance Report -----
if st.button('Download My Attendance Report'):
    df = pd.DataFrame({
        'Total Classes':[total_classes],
        'Classes Attended':[classes_attended],
        'Leaves Taken':[leaves_taken],
        'Attendance Percentage':[attendance_pct]
    })
    st.download_button('Download CSV', df.to_csv(index=False), 'attendance_report.csv')

# ----- Footer -----
st.markdown("---")
st.markdown("<center><span style='color:#B2B2B2;'>Made with ❤️ using Streamlit</span></center>", unsafe_allow_html=True)
