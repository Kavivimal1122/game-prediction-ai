import streamlit as st
import pandas as pd

# Load Data
df = pd.read_csv("Qus.CSV", header=None)
df.columns = ["Number"]
df = df.dropna()
df["Number"] = df["Number"].astype(int)

# Create Transition Matrix
transition = pd.crosstab(df["Number"][:-1], df["Number"][1:])

st.set_page_config(page_title="Game Prediction AI", layout="centered")

st.title("🎯 Game Result Prediction AI")
st.write("Prediction based on historical data")

user_input = st.number_input("Enter Current Game Result (0-9)", min_value=0, max_value=9)

if st.button("Predict Next Result"):
    if user_input in transition.index:
        probs = transition.loc[user_input]
        prediction = probs.idxmax()
        confidence = round((probs.max() / probs.sum()) * 100, 2)

        st.success(f"Predicted Next Number: {prediction}")
        st.info(f"Confidence Level: {confidence}%")
    else:
        st.warning("Not enough data for this number.")