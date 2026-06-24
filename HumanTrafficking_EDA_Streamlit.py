#------------------------------------------------------------------------------
#Extra credit (5 points)
#Create a streamlit app that shows all 5 hatracks titled "HumanTrafficking_EDA_Streamlit_YOURLASTNAME.py"
# Upload your commented code. You can format the streamlit app any way you wish but all 5 hat racks must be shown.

# Hint: See GlobalHappiness_EDA_StreamlitApp.py for an example. You may vibe code (use AI) and then understand the
# code snippets using pythontutor.com to write comments explaining the code in the script
# COMMENT EVERY CODE CHUNK in the script IN DETAIL (code chunk = related lines of code) to receive the extra credit
#------------------------------------------------------------------------------#------------------------------------------------------------------------------

#---------------------------------------------------------------------------------------
# Name: Omar Abdul-Rahman
# This Streamlit app does an exploratory data analysis of human trafficking
# from the global_oc_index data using all Five Hat Racks.
# Resource: Module 9 Class code, Five Hat Racks handout, Matplotlib, Plotly, and Streamlit cheat sheets
#---------------------------------------------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import streamlit as st

# Load dataset
df = pd.read_excel("global_oc_index-1.xlsx", sheet_name="Dataset")

# Clean column names
df.columns = df.columns.str.strip()

# Filter for 2023
df_2023 = df[df["Year"] == 2023]

st.title("Human Trafficking EDA")

# -----------------------------
# HAT RACK 1: Location
# -----------------------------
st.header("Hat Rack 1: Location")

fig_map = px.choropleth(
    df_2023,
    locations="Country",
    locationmode="country names",
    color="Human trafficking",
    hover_name="Country",
    hover_data=["Human trafficking"],
    color_continuous_scale="Reds",
    title="Human Trafficking by Location in 2023",
    template="plotly"
)

st.plotly_chart(fig_map)

# -----------------------------
# HAT RACK 2: Time
# -----------------------------
st.header("Hat Rack 2: Time")

countries = ["United States", "Mexico", "Brazil", "India", "South Africa"]

df_time = df[
    (df["Country"].isin(countries)) &
    (df["Year"].isin([2021, 2023]))
]

fig_time, ax = plt.subplots()

for country in countries:
    temp = df_time[df_time["Country"] == country]
    ax.plot(temp["Year"], temp["Human trafficking"], marker="o", label=country)

ax.set_title("Human Tracking Over Time (2021 vs 2023)")
ax.set_xlabel("Year")
ax.set_ylabel("Human Trafficking Score")
ax.set_xticks([2021, 2023])
ax.legend()

st.pyplot(fig_time)

# -----------------------------
# HAT RACK 3: Continuum
# -----------------------------
st.header("Hat Rack 3: Continuum")

fig_hist, ax = plt.subplots()
ax.hist(df_2023["Human trafficking"], color="purple")

ax.set_title("Distribution of Human Trafficking Scores (2023)")
ax.set_xlabel("Human Trafficking Score (2023)")
ax.set_ylabel("Number of Countries")

st.pyplot(fig_hist)

# -----------------------------
# HAT RACK 4: Ranking
# -----------------------------
st.header("Hat Rack 4: Ranking")

top_5 = df_2023.sort_values("Human trafficking", ascending=False).head(5)
bottom_5 = df_2023.sort_values("Human trafficking", ascending=True).head(5)

fig_top, ax = plt.subplots()
ax.barh(top_5["Country"], top_5["Human trafficking"], color="red")
ax.set_title("5 Countries with Highest Human Trafficking")
ax.set_xlabel("Human Trafficking Score")
ax.set_ylabel("Country")
ax.invert_yaxis()

st.pyplot(fig_top)

fig_bottom, ax = plt.subplots()
ax.barh(bottom_5["Country"], bottom_5["Human trafficking"], color="blue")
ax.set_title("5 Countries with Lowest Human Trafficking")
ax.set_xlabel("Human Trafficking Score")
ax.set_ylabel("Country")
ax.invert_yaxis()

st.pyplot(fig_bottom)

# -----------------------------
# HAT RACK 5: Lookup
# -----------------------------
st.header("Hat Rack 5: Lookup")

df_lookup = df[df["Year"].isin([2021, 2023])]

country_list = sorted(df_lookup["Country"].unique())
selected = st.selectbox("Select a coun exploretry:", country_list)

selected_data = df_lookup[df_lookup["Country"] == selected]

fig_lookup, ax = plt.subplots()
ax.bar(selected_data["Year"].astype(str), selected_data["Human trafficking"])

ax.set_title(f"{selected}: Change in Human Trafficking from 2021 to 2023")
ax.set_xlabel("Human Trafficking Score")
ax.set_ylabel("")

st.pyplot(fig_lookup)

st.dataframe(selected_data[["Country", "Year", "Human trafficking", "Arms trafficking"]])