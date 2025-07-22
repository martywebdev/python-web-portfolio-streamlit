import streamlit as st
import pandas
from lorem_text import  lorem

st.set_page_config(layout="wide")
st.header("The Best Company")
st.write(lorem.paragraph())

st.header("Our Team")
df = pandas.read_csv("company-data.csv")

cols = st.columns(3)
for i, (_, row) in enumerate(df.iterrows()):
    col = cols[i % 3]
    with col:
        st.subheader(f"{row['first name'].title()} {row['last name'].title()}")
        st.write(f"Role: {row['role']}")
        st.image(f"company-images/{row['image']}", width=150)  # assuming images are in an 'images' folder

    if (i + 1) % 3 == 0:
        cols = st.columns(3)
