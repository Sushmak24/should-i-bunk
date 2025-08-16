import streamlit as st
import pandas as pd
import random
from streamlit_extras.let_it_rain import rain
st.markdown("""
    <style>
    .custom-predict-btn {
        background: linear-gradient(90deg, #a259f7 60%, #1dcaff 100%);
        color: white !important;
        font-size: 16px !important;
        font-weight: 600;
        border: none;
        border-radius: 6px;
        padding: 0.45em 1.4em;
        margin: 0.7em 0;
        display: inline-block;
        box-shadow: 0 2px 12px #a259f723;
        cursor: pointer;
        transition: 0.3s;
    }
    .custom-predict-btn:hover {
        background: linear-gradient(90deg, #1dcaff 60%, #a259f7 100%);
        box-shadow: 0 3px 24px #a259f781;
        color: #fff !important;
    }
    </style>
""", unsafe_allow_html=True)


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
        /* Custom styling for Streamlit button */
        .stButton > button {
            background: linear-gradient(90deg, #a259f7 60%, #1dcaff 100%) !important;
            color: white !important;
            font-size: 16px !important;
            font-weight: 600 !important;
            border: none !important;
            border-radius: 6px !important;
            padding: 0.45em 1.4em !important;
            box-shadow: 0 2px 12px #a259f723 !important;
            transition: all 0.3s ease !important;
            width: 100% !important;
        }
        .stButton > button:hover {
            background: linear-gradient(90deg, #1dcaff 60%, #a259f7 100%) !important;
            box-shadow: 0 3px 24px #a259f781 !important;
            color: #fff !important;
            transform: translateY(-1px) !important;
        }
        .stButton > button:active {
            transform: translateY(0px) !important;
        }
    </style>
""", unsafe_allow_html=True)

# ----- Shining Headings -----
st.markdown('<div class="shine">Should I Bunk?</div>', unsafe_allow_html=True)
st.markdown('<div class="shine-secondary">Attendance Assistant</div>', unsafe_allow_html=True)


# ----- Description -----
st.write("A smart assistant to guide your attendance decisions")
st.write("")  # Just for space

with st.expander("ℹ️ Your Attendance Info", expanded=True):
    total_classes = st.selectbox(
        "Total Classes", 
        options=list(range(0, 300)), 
        index=0
    )
    classes_attended = st.selectbox(
        "Classes Attended", 
        options=list(range(0, total_classes + 1))
    )
    leaves_taken = st.selectbox(
        "Leaves Taken (Excused/Left Early)", 
        options=list(range(0, total_classes - classes_attended + 1))
    )

# ----- Attendance Calculations (for display only) -----
if total_classes > 0:
    attendance_pct = (classes_attended / total_classes) * 100
else:
    attendance_pct = 0

# ----- Progress Bar and Slider -----
st.markdown("### Attendance Progress")
st.progress(attendance_pct / 100)

st.markdown(f'**Attendance Percentage:** {attendance_pct:.1f}%')

required_pct = st.slider('Enter required minimum attendance (%)', 0, 100, 75)

# ----- Clickable Predict Button - ALL LOGIC INSIDE HERE -----
predict_clicked = st.button("🔍 Check My Prediction")

if predict_clicked:
    if total_classes == 0:
        st.markdown('<div class="result">❗ Please enter valid number of classes.</div>', unsafe_allow_html=True)
    elif attendance_pct == 0:
        st.markdown('<div class="result">Please update your attendance info above.</div>', unsafe_allow_html=True)
    elif attendance_pct < required_pct:
        st.markdown('<div class="result">⚠️ You should not bunk! Your attendance is below required threshold.</div>', unsafe_allow_html=True)
    elif attendance_pct >= required_pct + 10:
        st.markdown('<div class="result">🎉 You are safe to bunk! Relax!</div>', unsafe_allow_html=True)
        
        # 🎉 Trigger confetti animation
        rain(
            emoji="🎉",
            font_size=54,
            falling_speed=5,
            animation_length="infinite"
        )

    else:
       st.markdown(
            """<div class="result">🙂 Attend today if possible. You're close to the required percentage.</div>""",
            unsafe_allow_html=True
        )

    # ----- Attendance Forecast -----
    if total_classes > 0 and required_pct > 0:
        max_bunks_left = int(
            (classes_attended - required_pct/100 * total_classes)
            / (required_pct/100)
        )
        if max_bunks_left < 0:
            max_bunks_left = 0
        st.markdown(f'<div class="result">📊 Maximum bunks you can take: {max_bunks_left}</div>', unsafe_allow_html=True)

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

