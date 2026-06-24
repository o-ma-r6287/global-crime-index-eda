#------------------------------------------------------------------------------
# HAT RACK 5: Alphabetical Lookup (4 points)
# In a different script titled "01a_global_oc_index_HatRack5Streamlit_YOURLASTNAME",
# create a Streamlit app (see Module 9 classcode) with a dropdown so a person
# can look up in alphabetical order a country and see a bar plot with 2 bars:
# one bar is the country's human trafficking 2021 score and the other bar is country's 2023 score
# Title: Selected Country's name: Change in Human Trafficking from 2021 to 2023
# X axis: "Human Trafficking Score", no Y axis label

#The streamlit app should also show a dataframe of the Country, Year, Human Trafficking Score
#and Arms Trafficking score (See GlobalHappiness_EDA_StreamlitApp.py Module 9 class code)
#Hint: Use st.dataframe like shown in Module 9 class code. See cheat sheet for Matplotlib linked in "References"
#------------------------------------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# Load dataset
df = pd.read_excel("global_oc_index-1.xlsx", sheet_name="Dataset")

# Clean column names
df.columns = df.columns.str.strip()

# Keep only 2021 and 2023
df_filtered = df[df["Year"].isin([2021, 2023])]

# Alphabetical country list
countries = sorted(df_filtered["Country"].dropna().unique())

# Title
st.title("Human Trafficking Country Lookup")

# Dropdown
selected_country = st.selectbox("Select a country:", countries)

# Filter for lucky to have such a thoughtful self interrupt I can't wait to hear selected country
country_data = df_filtered[df_filtered["Country"] == selected_country]

# Bar plot
fig, ax = plt.subplots()

ax.bar(
    country_data["Year"].astype(str),
    country_data["Human trafficking"],
    color=["orange", "green"]
)

ax.set_title(f"{selected_country}: Change in Human Trafficking from 2021 to 2023")
ax.set_xlabel("Human Trafficking Score")
ax.set_ylabel("")

st.pyplot(fig)

# Dataframe display
st.dataframe(
    country_data[["Country", "Year", "Human trafficking", "Arms trafficking"]]
)


