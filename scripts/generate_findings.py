import os
import pandas as pd

# --------------------------------------------------
# 1. DEFINE FILE PATHS
# --------------------------------------------------

input_file = "data/processed/cleaned_covid_data.csv"
output_folder = "outputs"
output_file = os.path.join(output_folder, "key_findings.txt")

# --------------------------------------------------
# 2. CREATE OUTPUT FOLDERS
# --------------------------------------------------

os.makedirs(output_folder, exist_ok=True)
os.makedirs(os.path.join(output_folder, "figures"), exist_ok=True)

# --------------------------------------------------
# 3. LOAD DATASET
# --------------------------------------------------

print("\nGENERATING KEY COVID-19 FINDINGS")
print("=" * 55)

if not os.path.exists(input_file):
    raise FileNotFoundError(
        f"Dataset not found: {input_file}\n"
        "Please run clean_data.py first."
    )

df = pd.read_csv(input_file, low_memory=False)

df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\nDataset loaded successfully.")
print("Total records:", len(df))

# --------------------------------------------------
# 4. FILTER INDIVIDUAL COUNTRY RECORDS
# --------------------------------------------------

country_df = df[
    df["code"].notna() &
    df["continent"].notna()
].copy()

# --------------------------------------------------
# 5. FIND TOP COUNTRIES BY CASES
# --------------------------------------------------

cases_data = country_df.dropna(subset=["total_cases"])

country_cases = (
    cases_data.groupby(["country", "code"])["total_cases"]
    .max()
    .sort_values(ascending=False)
    .head(10)
)

# --------------------------------------------------
# 6. FIND TOP COUNTRIES BY DEATHS
# --------------------------------------------------

deaths_data = country_df.dropna(subset=["total_deaths"])

country_deaths = (
    deaths_data.groupby(["country", "code"])["total_deaths"]
    .max()
    .sort_values(ascending=False)
    .head(10)
)

# --------------------------------------------------
# 7. FIND TOP COUNTRIES BY FULL VACCINATION
# --------------------------------------------------

vaccination_data = country_df.dropna(
    subset=["people_fully_vaccinated"]
)

country_vaccinations = (
    vaccination_data.groupby(["country", "code"])[
        "people_fully_vaccinated"
    ]
    .max()
    .sort_values(ascending=False)
    .head(10)
)

# --------------------------------------------------
# 8. FIND TOP COUNTRIES BY VACCINATION RATE
# --------------------------------------------------

rate_data = country_df.dropna(
    subset=["people_fully_vaccinated_per_hundred"]
)

country_vaccination_rate = (
    rate_data.groupby(["country", "code"])[
        "people_fully_vaccinated_per_hundred"
    ]
    .max()
    .sort_values(ascending=False)
    .head(10)
)

# --------------------------------------------------
# 9. GET GLOBAL COVID-19 SUMMARY
# --------------------------------------------------

world_df = df[df["country"] == "World"].copy()
world_df = world_df.sort_values("date")

if not world_df.empty:
    latest_world = world_df.iloc[-1]
else:
    latest_world = None

# --------------------------------------------------
# 10. GET DATASET DATE RANGE
# --------------------------------------------------

valid_dates = df["date"].dropna()

if not valid_dates.empty:
    start_date = valid_dates.min().strftime("%d-%m-%Y")
    end_date = valid_dates.max().strftime("%d-%m-%Y")
else:
    start_date = "Not available"
    end_date = "Not available"

# --------------------------------------------------
# 11. GENERATE FINDINGS REPORT
# --------------------------------------------------

with open(output_file, "w", encoding="utf-8") as file:

    file.write("GLOBAL COVID-19 DATA ANALYSIS\n")
    file.write("KEY FINDINGS\n")
    file.write("=" * 60 + "\n\n")

    file.write("1. DATASET OVERVIEW\n")
    file.write("-" * 40 + "\n")
    file.write(f"Total records: {len(df):,}\n")
    file.write(f"Total columns: {len(df.columns)}\n")
    file.write(f"Date range: {start_date} to {end_date}\n")
    file.write(
        f"Countries/territories represented: "
        f"{country_df['country'].nunique()}\n\n"
    )

    file.write("2. TOP 10 COUNTRIES BY TOTAL CASES\n")
    file.write("-" * 40 + "\n")

    if not country_cases.empty:
        for rank, (name, value) in enumerate(
            country_cases.items(), start=1
        ):
            file.write(f"{rank}. {name}: {value:,.0f}\n")
    else:
        file.write("No case data available.\n")

    file.write("\n3. TOP 10 COUNTRIES BY TOTAL DEATHS\n")
    file.write("-" * 40 + "\n")

    if not country_deaths.empty:
        for rank, (name, value) in enumerate(
            country_deaths.items(), start=1
        ):
            file.write(f"{rank}. {name}: {value:,.0f}\n")
    else:
        file.write("No death data available.\n")

    file.write("\n4. TOP 10 COUNTRIES BY FULL VACCINATION COUNT\n")
    file.write("-" * 40 + "\n")

    if not country_vaccinations.empty:
        for rank, (name, value) in enumerate(
            country_vaccinations.items(), start=1
        ):
            file.write(f"{rank}. {name}: {value:,.0f}\n")
    else:
        file.write("No vaccination data available.\n")

    file.write("\n5. TOP 10 COUNTRIES BY FULL VACCINATION RATE\n")
    file.write("-" * 40 + "\n")

    if not country_vaccination_rate.empty:
        for rank, (name, value) in enumerate(
            country_vaccination_rate.items(), start=1
        ):
            file.write(f"{rank}. {name}: {value:.2f}%\n")
    else:
        file.write("No vaccination-rate data available.\n")

    file.write("\n6. GLOBAL COVID-19 SUMMARY\n")
    file.write("-" * 40 + "\n")

    if latest_world is not None:

        file.write(
            f"Latest available date: "
            f"{latest_world['date'].strftime('%d-%m-%Y') if pd.notna(latest_world['date']) else 'Not available'}\n"
        )

        for column, label in [
            ("total_cases", "Reported total cases"),
            ("total_deaths", "Reported total deaths"),
            ("people_fully_vaccinated", "People fully vaccinated"),
        ]:

            value = latest_world[column]

            if pd.notna(value):
                file.write(f"{label}: {value:,.0f}\n")
            else:
                file.write(f"{label}: Not available\n")

    else:
        file.write("World-level aggregate data not available.\n")

    file.write("\n7. GENERAL OBSERVATIONS\n")
    file.write("-" * 40 + "\n")

    file.write(
        "The dataset provides information about COVID-19 cases, "
        "deaths, testing, hospital admissions, and vaccination.\n"
    )

    file.write(
        "The country rankings are based on the maximum reported "
        "cumulative values available for each country.\n"
    )

    file.write(
        "Vaccination counts and vaccination rates represent "
        "different measures and should be interpreted separately.\n"
    )

    file.write(
        "Missing values may occur because certain indicators "
        "were not reported or were unavailable.\n"
    )

    file.write(
        "\nNote: These findings are descriptive and do not establish "
        "causal relationships.\n"
    )

# --------------------------------------------------
# 12. DISPLAY COMPLETION MESSAGE
# --------------------------------------------------

print("\nKey findings generated successfully!")
print("Output file:", output_file)

print("\nTop 5 countries by total cases:")
print(country_cases.head(5))

print("\nTop 5 countries by total deaths:")
print(country_deaths.head(5))

print("\nTop 5 countries by full vaccination count:")
print(country_vaccinations.head(5))

print("\nTop 5 countries by full vaccination rate:")
print(country_vaccination_rate.head(5))

print("\nPROCESS COMPLETED SUCCESSFULLY!")
