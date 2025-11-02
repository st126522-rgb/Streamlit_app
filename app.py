import streamlit as st
import plotly.express as px
import pandas as pd

# Title
st.title("Interactive Plotly Chart with Streamlit")

# Sample Data
df = px.data.gapminder()

# Sidebar
st.sidebar.header("User Input")

year = st.sidebar.slider("Select Year", int(df["year"].min()), int(df["year"].max()), 2007)
continent = st.sidebar.selectbox("Select Continent", ["All"] + sorted(df["continent"].unique().tolist()))

# Filter Data
if continent != "All":
    filtered_df = df[(df["year"] == year) & (df["continent"] == continent)]
else:
    filtered_df = df[df["year"] == year]

# Plot
fig = px.scatter(
    filtered_df,
    x="gdpPercap",
    y="lifeExp",
    size="pop",
    color="continent",
    hover_name="country",
    log_x=True,
    size_max=60,
    title=f"Life Expectancy vs GDP per Capita ({year})"
)

st.plotly_chart(fig, use_container_width=True)

st.write("Data preview:", filtered_df.head())
