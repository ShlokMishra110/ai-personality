import streamlit as st
from model import PersonalityModel

# Initialize model
model = PersonalityModel()

st.set_page_config(page_title="AI Personality Predictor")

st.title("🎭 AI Personality Predictor")
st.write("Paste any text and discover personality insights!")

# Input
user_input = st.text_area("Enter text here:")

# Optional UI polish (makes it feel smarter)
if user_input:
    st.progress(min(len(user_input) / 500, 1.0))

# Button
if st.button("Analyze"):
    if user_input.strip() == "":
        st.warning("Please enter some text")
    else:
        # 🔥 Model predictions
        traits = model.predict_traits(user_input)
        tone = model.predict_tone(user_input)
        profession = model.predict_profession(user_input)

        # Output
        st.subheader("🧠 Personality Traits")
        st.write(traits)

        st.subheader("🎯 Tone Detection")
        st.write(tone)

        st.subheader("💼 Predicted Profession")
        st.write(profession)

        st.success("Analysis complete ✅")