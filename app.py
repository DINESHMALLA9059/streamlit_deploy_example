import streamlit as st

st.set_page_config(page_title="Student Predictor")

st.title("🎓 Student Result Predictor")

st.write("Predict whether a student will pass based on study hours.")

hours = st.slider("Study Hours Per Day", 0, 12)

if st.button("Predict Result"):

    if hours >= 5:
        st.success("✅ Student will PASS")
    else:
        st.error("❌ Student may FAIL")