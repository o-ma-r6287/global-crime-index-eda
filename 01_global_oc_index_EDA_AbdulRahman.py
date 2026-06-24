#---------------------------------------------------------------------------------------
# Name: Omar Abdul-Rahman
# This file does an exploratory data analysis of human trafficking
# from the global_oc_index data using the Five Hat Racks
#---------------------------------------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# Load dataset (IMPORTANT: correct sheet)
df = pd.read_excel(
    "global_oc_index-1.xlsx",
    sheet_name="Dataset"
)

# Clean column names (prevents hidden space bugs)
df.columns = df.columns.str.strip()

# Filter for 2023
df_2023 = df[df["Year"] == 2023]

#-----------------------------------------------------------------------------
# HAT RACK 1: Choropleth Map
#-----------------------------------------------------------------------------

fig = px.choropleth(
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

fig.show()

#-----------------------------------------------------------------------------
# HAT RACK 2: Line Plot (2021 vs 2023)
#-----------------------------------------------------------------------------

chosen_countries = ["United States", "Mexico", "Brazil", "India", "South Africa"]

df_time = df[
    (df["Country"].isin(chosen_countries)) &
    (df["Year"].isin([2021, 2023]))
]

for country in chosen_countries:
    country_data = df_time[df_time["Country"] == country]

    plt.plot(
        country_data["Year"],
        country_data["Human trafficking"],
        marker="o",
        label=country
    )

plt.title("Human Tracking Over Time (2021 vs 2023)")
plt.xlabel("Year")
plt.ylabel("Human Trafficking Score")
plt.xticks([2021, 2023])
plt.legend()
plt.show()

#------------------------------------------------------------------------------
# HAT RACK 3: Histogram
#------------------------------------------------------------------------------

plt.hist(
    df_2023["Human trafficking"],
    color="purple",
    edgecolor="black"
)

plt.title("Distribution of Human Trafficking Scores (2023)")
plt.xlabel("Human Trafficking Score (2023)")
plt.ylabel("Number of Countries")
plt.show()

#------------------------------------------------------------------------------
# HAT RACK 4: Barplots (Top 5 + Bottom 5)
#------------------------------------------------------------------------------

top_5 = df_2023.sort_values("Human trafficking", ascending=False).head(5)

plt.barh(top_5["Country"], top_5["Human trafficking"], color="red")
plt.title("5 Countries with Highest Human Trafficking")
plt.xlabel("Human Trafficking Score")
plt.ylabel("Country")
plt.gca().invert_yaxis()
plt.show()

bottom_5 = df_2023.sort_values("Human trafficking", ascending=True).head(5)

plt.barh(bottom_5["Country"], bottom_5["Human trafficking"], color="blue")
plt.title("5 Countries with Lowest Human Trafficking")
plt.xlabel("Human Trafficking Score")
plt.ylabel("Country")
plt.gca().invert_yaxis()
plt.show()


