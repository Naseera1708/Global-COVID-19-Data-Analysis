import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# --------------------------------------------------
# 1. LOAD THE CLEANED DATASET
# --------------------------------------------------

file_path = "data/processed/cleaned_covid_data.csv"

df = pd.read_csv(file_path, low_memory=False)

print("\nGLOBAL COVID-19 DATA VISUALIZATION")
print("=" * 60)

# --------------------------------------------------
# 2. DATA PREPARATION
# --------------------------------------------------

df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Create output directory
os.makedirs("outputs/figures", exist_ok=True)

# Set visualization style
sns.set_theme(style="whitegrid")

# Filter individual country records
country_df = df[
    df["code"].notna() &
    df["continent"].notna()
].copy()

# --------------------------------------------------
# 3. COUNTRY-WISE DATA AGGREGATION
# --------------------------------------------------

country_data = country_df.groupby(
    ["country", "code"]
).agg(
    total_cases=("total_cases", "max"),
    total_deaths=("total_deaths", "max"),
    people_fully_vaccinated=("people_fully_vaccinated", "max")
).reset_index()

print("\nCountry-wise data prepared successfully.")

# --------------------------------------------------
# 4. VISUALIZATION 1:
# TOP 10 COUNTRIES BY COVID-19 CASES
# --------------------------------------------------

top_cases = country_data.dropna(
    subset=["total_cases"]
).nlargest(10, "total_cases")

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_cases,
    x="total_cases",
    y="country"
)

plt.title(
    "Top 10 Countries by Total COVID-19 Cases",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total Reported Cases", fontsize=12)
plt.ylabel("Country", fontsize=12)

plt.tight_layout()

plt.savefig(
    "outputs/figures/top_10_cases.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("1. Top 10 COVID-19 cases graph generated.")

# --------------------------------------------------
# 5. VISUALIZATION 2:
# TOP 10 COUNTRIES BY COVID-19 DEATHS
# --------------------------------------------------

top_deaths = country_data.dropna(
    subset=["total_deaths"]
).nlargest(10, "total_deaths")

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_deaths,
    x="total_deaths",
    y="country"
)

plt.title(
    "Top 10 Countries by Total COVID-19 Deaths",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Total Reported Deaths", fontsize=12)
plt.ylabel("Country", fontsize=12)

plt.tight_layout()

plt.savefig(
    "outputs/figures/top_10_deaths.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("2. Top 10 COVID-19 deaths graph generated.")

# --------------------------------------------------
# 6. VISUALIZATION 3:
# TOP 10 COUNTRIES BY FULLY VACCINATED PEOPLE
# --------------------------------------------------

top_vaccinations = country_data.dropna(
    subset=["people_fully_vaccinated"]
).nlargest(10, "people_fully_vaccinated")

plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_vaccinations,
    x="people_fully_vaccinated",
    y="country"
)

plt.title(
    "Top 10 Countries by Fully Vaccinated Population",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("People Fully Vaccinated", fontsize=12)
plt.ylabel("Country", fontsize=12)

plt.tight_layout()

plt.savefig(
    "outputs/figures/top_10_vaccinations.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("3. Top 10 vaccination graph generated.")

# --------------------------------------------------
# 7. VISUALIZATION 4:
# GLOBAL DAILY NEW COVID-19 CASES
# --------------------------------------------------

world_data = df[
    df["country"] == "World"
][["date", "new_cases"]].copy()

world_data = world_data.dropna(
    subset=["date", "new_cases"]
)

world_data = world_data.sort_values("date")

plt.figure(figsize=(14, 7))

sns.lineplot(
    data=world_data,
    x="date",
    y="new_cases"
)

plt.title(
    "Global Daily New COVID-19 Cases Over Time",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Date", fontsize=12)
plt.ylabel("Daily New Cases", fontsize=12)

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "outputs/figures/global_daily_cases.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("4. Global daily cases trend graph generated.")

# --------------------------------------------------
# 8. DISPLAY VISUALIZATION SUMMARY
# --------------------------------------------------

print("\n" + "=" * 60)
print("ALL VISUALIZATIONS GENERATED SUCCESSFULLY!")
print("=" * 60)

print("\nGenerated Graph Files:")

print("1. outputs/figures/top_10_cases.png")
print("2. outputs/figures/top_10_deaths.png")
print("3. outputs/figures/top_10_vaccinations.png")
print("4. outputs/figures/global_daily_cases.png")

print("\nTotal Visualizations: 4")
