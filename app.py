import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

st.title("Scratch: Streamlit + Matplotlib")

df = pd.DataFrame({"month": ["Apr", "May", "Jun"], "woba": [0.310, 0.345, 0.330]})

fig, ax = plt.subplots()
ax.plot(df["month"], df["woba"])
st.pyplot(fig)

st.dataframe(df)
