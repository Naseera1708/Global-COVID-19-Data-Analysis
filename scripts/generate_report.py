import os
import pandas as pd

from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Table,
    TableStyle,
    Image
)


# ==================================================
# 1. PROJECT PATHS
# ==================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATA_FILE = os.path.join(
    BASE_DIR,
    "data",
    "processed",
    "cleaned_covid_data.csv"
)

FIGURE_DIR = os.path.join(
    BASE_DIR,
    "outputs",
    "figures"
)

OUTPUT_DIR = os.path.join(
    BASE_DIR,
    "documentation"
)

OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "Global_COVID_19_Data_Analysis_Report.pdf"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)


# ==================================================
# 2. REGISTER TIMES NEW ROMAN FONTS
# ==================================================

font_files = {
    "TNR": "times.ttf",
    "TNR-Bold": "timesbd.ttf",
    "TNR-Italic": "timesi.ttf",
    "TNR-BoldItalic": "timesbi.ttf"
}

registered_fonts = {}

for font_name, filename in font_files.items():

    possible_paths = [
        os.path.join(BASE_DIR, filename),
        os.path.join(BASE_DIR, "fonts", filename),
        os.path.join(BASE_DIR, "scripts", filename)
    ]

    for font_path in possible_paths:

        if os.path.exists(font_path):

            pdfmetrics.registerFont(
                TTFont(font_name, font_path)
            )

            registered_fonts[font_name] = True
            break


if len(registered_fonts) == 4:

    FONT = "TNR"
    BOLD_FONT = "TNR-Bold"
    ITALIC_FONT = "TNR-Italic"

    pdfmetrics.registerFontFamily(
        "TNR",
        normal="TNR",
        bold="TNR-Bold",
        italic="TNR-Italic",
        boldItalic="TNR-BoldItalic"
    )

else:

    print("Times New Roman files not found. Using Times fallback.")

    FONT = "Times-Roman"
    BOLD_FONT = "Times-Bold"
    ITALIC_FONT = "Times-Italic"


# ==================================================
# 3. LOAD DATASET
# ==================================================

if not os.path.exists(DATA_FILE):

    raise FileNotFoundError(
        "Cleaned dataset not found. Run clean_data.py first."
    )

df = pd.read_csv(
    DATA_FILE,
    low_memory=False
)

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

print("Dataset loaded successfully.")
print("Dataset Shape:", df.shape)


# ==================================================
# 4. PREPARE ANALYSIS DATA
# ==================================================

country_df = df[
    df["code"].notna() &
    df["continent"].notna()
].copy()

country_count = country_df["country"].nunique()

start_date = df["date"].min()
end_date = df["date"].max()

if pd.notna(start_date):
    start_date = start_date.strftime("%d-%m-%Y")
else:
    start_date = "Not Available"

if pd.notna(end_date):
    end_date = end_date.strftime("%d-%m-%Y")
else:
    end_date = "Not Available"


def get_top_countries(column, limit=10):

    if column not in country_df.columns:
        return pd.DataFrame(columns=["country", column])

    result = (
        country_df.groupby("country")[column]
        .max()
        .dropna()
        .sort_values(ascending=False)
        .head(limit)
        .reset_index()
    )

    return result


top_cases = get_top_countries("total_cases")
top_deaths = get_top_countries("total_deaths")

top_vaccinations = get_top_countries(
    "people_fully_vaccinated"
)

top_vaccination_rate = get_top_countries(
    "people_fully_vaccinated_per_hundred"
)

world_df = df[
    df["country"] == "World"
].sort_values("date")

latest_world = (
    world_df.iloc[-1]
    if not world_df.empty
    else None
)

missing_values = int(
    df.isnull().sum().sum()
)

duplicate_records = int(
    df.duplicated().sum()
)


# ==================================================
# 5. DOCUMENT SETTINGS
# ==================================================

document = SimpleDocTemplate(
    OUTPUT_FILE,
    pagesize=A4,
    rightMargin=50,
    leftMargin=50,
    topMargin=48,
    bottomMargin=50,
    title="Global COVID-19 Data Analysis",
    author="Naseera Parveen M Y"
)

page_width, page_height = A4

content_width = page_width - 100


# ==================================================
# 6. DEFINE REPORT STYLES
# ==================================================

styles = getSampleStyleSheet()

cover_title = ParagraphStyle(
    "CoverTitle",
    fontName=BOLD_FONT,
    fontSize=18,
    leading=25,
    alignment=TA_CENTER,
    spaceAfter=8
)

company_style = ParagraphStyle(
    "CompanyStyle",
    fontName=BOLD_FONT,
    fontSize=14,
    leading=20,
    alignment=TA_CENTER
)

cover_subtitle = ParagraphStyle(
    "CoverSubtitle",
    fontName=ITALIC_FONT,
    fontSize=14,
    leading=20,
    alignment=TA_CENTER
)

cover_label = ParagraphStyle(
    "CoverLabel",
    fontName=BOLD_FONT,
    fontSize=12,
    leading=18,
    alignment=TA_CENTER
)

cover_content = ParagraphStyle(
    "CoverContent",
    fontName=FONT,
    fontSize=12,
    leading=18,
    alignment=TA_CENTER
)

main_heading = ParagraphStyle(
    "MainHeading",
    fontName=BOLD_FONT,
    fontSize=16,
    leading=21,
    alignment=TA_LEFT,
    spaceBefore=16,
    spaceAfter=12,
    keepWithNext=True
)

sub_heading = ParagraphStyle(
    "SubHeading",
    fontName=BOLD_FONT,
    fontSize=14,
    leading=19,
    alignment=TA_LEFT,
    spaceBefore=12,
    spaceAfter=9,
    keepWithNext=True
)

body_style = ParagraphStyle(
    "BodyStyle",
    fontName=FONT,
    fontSize=12,
    leading=18,
    alignment=TA_JUSTIFY,
    spaceAfter=12
)

list_style = ParagraphStyle(
    "ListStyle",
    fontName=FONT,
    fontSize=12,
    leading=18,
    alignment=TA_JUSTIFY,
    leftIndent=20,
    firstLineIndent=-15,
    spaceAfter=9
)

table_header = ParagraphStyle(
    "TableHeader",
    fontName=BOLD_FONT,
    fontSize=10,
    leading=14,
    alignment=TA_LEFT
)

table_body = ParagraphStyle(
    "TableBody",
    fontName=FONT,
    fontSize=10,
    leading=14,
    alignment=TA_LEFT
)

caption_style = ParagraphStyle(
    "CaptionStyle",
    fontName=ITALIC_FONT,
    fontSize=10,
    leading=15,
    alignment=TA_CENTER,
    spaceBefore=5,
    spaceAfter=12
)


# ==================================================
# 7. STORY AND HELPER FUNCTIONS
# ==================================================

story = []


def add_heading(text):

    story.append(
        Paragraph(
            escape(text),
            main_heading
        )
    )


def add_subheading(text):

    story.append(
        Paragraph(
            escape(text),
            sub_heading
        )
    )


def add_paragraph(text):

    story.append(
        Paragraph(
            escape(str(text)),
            body_style
        )
    )


def add_numbered_item(number, text):

    story.append(
        Paragraph(
            f"{number}. {escape(str(text))}",
            list_style
        )
    )


def add_bullet(text):

    story.append(
        Paragraph(
            "&#8226; " + escape(str(text)),
            list_style
        )
    )


def add_table(headers, rows, widths=None):

    data = []

    formatted_header = [
        Paragraph(
            escape(str(item)),
            table_header
        )
        for item in headers
    ]

    data.append(formatted_header)

    for row in rows:

        formatted_row = [
            Paragraph(
                escape(str(item)),
                table_body
            )
            for item in row
        ]

        data.append(formatted_row)

    if widths is None:
        widths = [
            content_width / len(headers)
        ] * len(headers)

    table = Table(
        data,
        colWidths=widths,
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.lightgrey
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "MIDDLE"
            ),
            (
                "LEFTPADDING",
                (0, 0),
                (-1, -1),
                7
            ),
            (
                "RIGHTPADDING",
                (0, 0),
                (-1, -1),
                7
            ),
            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                7
            ),
            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                7
            )
        ])
    )

    story.append(table)
    story.append(Spacer(1, 12))


def add_chart(filename, caption):

    image_path = os.path.join(
        FIGURE_DIR,
        filename
    )

    if not os.path.exists(image_path):

        add_paragraph(
            f"The visualization file {filename} was not found."
        )

        return

    chart = Image(image_path)

    max_width = content_width
    max_height = 300

    scale = min(
        max_width / chart.imageWidth,
        max_height / chart.imageHeight
    )

    chart.drawWidth = chart.imageWidth * scale
    chart.drawHeight = chart.imageHeight * scale

    chart.hAlign = "CENTER"

    story.append(Spacer(1, 8))
    story.append(chart)

    story.append(
        Paragraph(
            escape(caption),
            caption_style
        )
    )


def add_top_country_table(data, column, label):

    rows = []

    for _, row in data.iterrows():

        value = row[column]

        if pd.notna(value):

            if "rate" in column or "per_hundred" in column:
                formatted_value = f"{value:.2f}%"
            else:
                formatted_value = f"{value:,.0f}"

            rows.append([
                row["country"],
                formatted_value
            ])

    if rows:

        add_table(
            ["Country", label],
            rows,
            [content_width * 0.55, content_width * 0.45]
        )

    else:

        add_paragraph(
            "No sufficient data is available for this comparison."
        )


# ==================================================
# 8. PAGE NUMBER
# ==================================================

def add_page_number(canvas, doc):

    canvas.saveState()

    canvas.setFont(FONT, 10)

    canvas.drawCentredString(
        page_width / 2,
        25,
        str(canvas.getPageNumber())
    )

    canvas.restoreState()


# ==================================================
# 9. COVER PAGE
# ==================================================

story.append(Spacer(1, 35))

story.append(
    Paragraph(
        "GLOBAL COVID-19 DATA ANALYSIS",
        cover_title
    )
)

story.append(Spacer(1, 38))

story.append(
    Paragraph(
        "BASIXERA TECH INNOVATION PRIVATE LIMITED",
        company_style
    )
)

story.append(Spacer(1, 48))

story.append(
    Paragraph(
        "Internship Project Report",
        cover_subtitle
    )
)

story.append(Spacer(1, 45))

story.append(
    Paragraph(
        "Submitted By",
        cover_label
    )
)

story.append(Spacer(1, 8))

story.append(
    Paragraph(
        "Naseera Parveen M Y",
        cover_content
    )
)

story.append(Spacer(1, 22))

story.append(
    Paragraph(
        "Degree",
        cover_label
    )
)

story.append(Spacer(1, 8))

story.append(
    Paragraph(
        "B.Tech – Artificial Intelligence and Data Science",
        cover_content
    )
)

story.append(Spacer(1, 22))

story.append(
    Paragraph(
        "Academic Year",
        cover_label
    )
)

story.append(Spacer(1, 8))

story.append(
    Paragraph(
        "Second Year",
        cover_content
    )
)

story.append(Spacer(1, 22))

story.append(
    Paragraph(
        "Institution",
        cover_label
    )
)

story.append(Spacer(1, 8))

story.append(
    Paragraph(
        "Sri Sairam Engineering College",
        cover_content
    )
)

story.append(Spacer(1, 22))

story.append(
    Paragraph(
        "Location",
        cover_label
    )
)

story.append(Spacer(1, 8))

story.append(
    Paragraph(
        "Chennai, Tamil Nadu",
        cover_content
    )
)

story.append(Spacer(1, 22))

story.append(
    Paragraph(
        "Technologies Used",
        cover_label
    )
)

story.append(Spacer(1, 8))

story.append(
    Paragraph(
        "Python | Pandas | NumPy | Matplotlib | Seaborn",
        cover_content
    )
)

story.append(PageBreak())


# ==================================================
# 10. INTRODUCTION
# ==================================================

add_heading("1. INTRODUCTION")

add_paragraph(
    "COVID-19 was a major global public health event that "
    "affected countries across the world. It created significant "
    "challenges for healthcare systems, economies, and everyday "
    "life. Monitoring the spread of the disease became important "
    "for understanding its impact."
)

add_paragraph(
    "The pandemic generated a large amount of information "
    "related to reported cases, deaths, testing, hospital "
    "admissions, and vaccination. Data analysis helps organize "
    "this information and identify meaningful patterns."
)

add_paragraph(
    "This project focuses on exploring, cleaning, analyzing, "
    "and visualizing global COVID-19 data using Python libraries. "
    "It examines country-wise cases, deaths, vaccination progress, "
    "and global daily reported cases."
)


# ==================================================
# 11. PROJECT OVERVIEW
# ==================================================

add_heading("2. PROJECT OVERVIEW")

add_paragraph(
    "The Global COVID-19 Data Analysis project aims to examine "
    "worldwide COVID-19 statistics and discover meaningful "
    "patterns through data analysis and visualization."
)

add_paragraph(
    "The project uses Python as the primary programming "
    "language. Pandas and NumPy are used for data processing "
    "and numerical operations, while Matplotlib and Seaborn "
    "are used to create graphical representations."
)

add_paragraph(
    "The project provides practical experience in working "
    "with a large real-world dataset and applying data "
    "exploration, preprocessing, analysis, and visualization "
    "techniques."
)


# ==================================================
# 12. PROBLEM STATEMENT
# ==================================================

add_heading("3. PROBLEM STATEMENT")

add_paragraph(
    "The COVID-19 pandemic generated extensive data from "
    "different countries and reporting locations. This data "
    "includes daily cases, cumulative cases, deaths, testing "
    "statistics, and vaccination information."
)

add_paragraph(
    "Analyzing such a large dataset manually is difficult "
    "and time-consuming. A systematic data analysis approach "
    "is required to understand country-wise differences, "
    "identify trends, and present the information clearly."
)

add_paragraph(
    "This project addresses the problem by applying data "
    "cleaning, exploratory data analysis, statistical "
    "calculations, and data visualization techniques to "
    "the global COVID-19 dataset."
)


# ==================================================
# 13. OBJECTIVES
# ==================================================

add_heading("4. OBJECTIVES OF THE PROJECT")

add_paragraph(
    "The main objectives of this project are:"
)

objectives = [
    "To understand the structure and characteristics of the global COVID-19 dataset.",
    "To explore the available columns, data types, and records.",
    "To identify missing values and duplicate records.",
    "To perform data cleaning and preprocessing.",
    "To analyze reported COVID-19 cases across countries.",
    "To compare reported COVID-19 deaths across countries.",
    "To examine full vaccination counts and vaccination rates.",
    "To analyze global daily reported COVID-19 cases.",
    "To create meaningful visualizations using Matplotlib and Seaborn.",
    "To interpret the results and identify useful trends.",
    "To present the findings through a structured analysis report."
]

for number, item in enumerate(objectives, start=1):
    add_numbered_item(number, item)


# ==================================================
# 14. DATASET DESCRIPTION
# ==================================================

add_heading("5. DATASET DESCRIPTION")

add_paragraph(
    "The dataset used in this project is the COVID-19 dataset "
    "provided by Our World in Data. It contains information "
    "about reported COVID-19 cases, deaths, testing, hospital "
    "admissions, vaccination progress, and demographic indicators."
)

add_paragraph(
    "The compact.csv file was downloaded from the Our World "
    "in Data COVID-19 data page. It contains country-wise "
    "and date-wise observations."
)

add_paragraph(
    f"The dataset used for this project contains {len(df):,} "
    f"records and {len(df.columns)} columns."
)

add_subheading("Dataset Information")

dataset_rows = [
    ["Dataset Source", "Our World in Data"],
    ["File Name", "compact.csv"],
    ["File Format", "CSV"],
    ["Total Records", f"{len(df):,}"],
    ["Total Columns", str(len(df.columns))],
    ["Date Range", f"{start_date} to {end_date}"],
    ["Countries / Territories", str(country_count)]
]

add_table(
    ["Description", "Details"],
    dataset_rows,
    [content_width * 0.38, content_width * 0.62]
)

add_subheading("Important Dataset Attributes")

attributes = [
    ["country", "Name of the country or reporting location."],
    ["date", "Date of the reported observation."],
    ["total_cases", "Cumulative reported COVID-19 cases."],
    ["new_cases", "Newly reported COVID-19 cases."],
    ["total_deaths", "Cumulative reported COVID-19 deaths."],
    ["new_deaths", "Newly reported COVID-19 deaths."],
    ["total_vaccinations", "Cumulative vaccine doses administered."],
    ["people_fully_vaccinated", "Number of people fully vaccinated."],
    ["people_fully_vaccinated_per_hundred", "Full vaccination coverage per hundred people."],
    ["population", "Estimated population of the location."],
    ["continent", "Continent associated with the location."]
]

add_table(
    ["Attribute", "Description"],
    attributes,
    [content_width * 0.40, content_width * 0.60]
)


# ==================================================
# 15. TOOLS AND TECHNOLOGIES
# ==================================================

add_heading("6. TOOLS AND TECHNOLOGIES USED")


technology_sections = [
    (
        "6.1 PYTHON",
        "Python is the primary programming language used in this "
        "project. It provides a simple and effective environment "
        "for data processing, analysis, and visualization."
    ),
    (
        "6.2 PANDAS",
        "Pandas is used for loading, organizing, cleaning, and "
        "manipulating the COVID-19 dataset. It provides DataFrame "
        "structures for handling large tabular datasets efficiently."
    ),
    (
        "6.3 NUMPY",
        "NumPy is used for numerical operations and mathematical "
        "calculations during data analysis."
    ),
    (
        "6.4 MATPLOTLIB",
        "Matplotlib is used to create graphs and charts that "
        "represent the results of the analysis."
    ),
    (
        "6.5 SEABORN",
        "Seaborn is used to create statistical visualizations "
        "and improve the presentation of analytical results."
    ),
    (
        "6.6 VISUAL STUDIO CODE",
        "Visual Studio Code is used as the development environment "
        "for writing, executing, and managing the Python scripts."
    )
]

for heading, description in technology_sections:

    add_subheading(heading)
    add_paragraph(description)


# ==================================================
# 16. DATA EXPLORATION
# ==================================================

add_heading("7. DATA EXPLORATION")

add_paragraph(
    "Data exploration is the initial stage of the project. "
    "It helps understand the dataset before performing "
    "detailed analysis."
)

add_paragraph(
    "The dataset is loaded using Pandas. The first few "
    "records are displayed to understand the structure "
    "and format of the data."
)

add_paragraph(
    "The number of rows and columns is examined to determine "
    "the size of the dataset. Column names and data types "
    "are also checked."
)

add_paragraph(
    "Missing values and duplicate records are examined. "
    "Statistical summaries are generated to identify "
    "important characteristics of numerical attributes."
)

add_subheading("Dataset Summary")

exploration_rows = [
    ["Total Records", f"{len(df):,}"],
    ["Total Columns", str(len(df.columns))],
    ["Countries / Territories", str(country_count)],
    ["Missing Field Values", f"{missing_values:,}"],
    ["Duplicate Records", f"{duplicate_records:,}"],
    ["Starting Date", start_date],
    ["Ending Date", end_date]
]

add_table(
    ["Description", "Value"],
    exploration_rows,
    [content_width * 0.45, content_width * 0.55]
)


# ==================================================
# 17. DATA CLEANING AND PREPROCESSING
# ==================================================

add_heading("8. DATA CLEANING AND PREPROCESSING")

add_paragraph(
    "Data cleaning is an important step that improves "
    "the organization and consistency of the dataset. "
    "The original COVID-19 dataset is examined and prepared "
    "before performing analysis."
)

add_subheading("8.1 HANDLING MISSING VALUES")

add_paragraph(
    "Missing values are identified using Pandas functions. "
    "The current cleaning script replaces missing values "
    "with zero in selected case, death, and vaccination "
    "columns within each country."
)

add_paragraph(
    "This is a simplifying assumption. A missing report "
    "does not necessarily indicate that the actual value "
    "was zero. Therefore, this treatment should be considered "
    "when interpreting the analytical results."
)

add_subheading("8.2 REMOVING DUPLICATE RECORDS")

add_paragraph(
    "Duplicate records are identified and removed to "
    "prevent repeated information from affecting the analysis."
)

add_subheading("8.3 DATE CONVERSION AND SORTING")

add_paragraph(
    "The date column is converted into a suitable datetime "
    "format. The records are arranged according to country "
    "and date to maintain chronological order."
)

add_subheading("8.4 SAVING THE CLEANED DATASET")

add_paragraph(
    "After preprocessing, the cleaned dataset is saved "
    "as a separate CSV file named cleaned_covid_data.csv "
    "inside the data/processed directory. This processed "
    "dataset is used for further analysis and visualization."
)


# ==================================================
# 18. EXPLORATORY DATA ANALYSIS
# ==================================================

add_heading("9. EXPLORATORY DATA ANALYSIS")

add_paragraph(
    "Exploratory Data Analysis (EDA) is performed to understand "
    "the patterns, distributions, and characteristics present "
    "in the COVID-19 dataset."
)

add_paragraph(
    "The analysis focuses on reported cases, reported deaths, "
    "vaccination statistics, and daily global case trends."
)

add_paragraph(
    "Country-wise comparisons are performed using the maximum "
    "available cumulative values for each country. This helps "
    "identify differences in reported statistics across "
    "different locations."
)


# ==================================================
# 19. COVID-19 CASES ANALYSIS
# ==================================================

add_heading("10. COVID-19 CASES ANALYSIS")

add_paragraph(
    "The COVID-19 cases analysis examines the cumulative "
    "reported cases across different countries. The total_cases "
    "column is used to identify countries with higher reported "
    "case counts."
)

add_paragraph(
    "The maximum available cumulative case value for each "
    "country is calculated. The countries are then arranged "
    "in descending order to identify the top ten locations."
)

add_subheading("Top 10 Countries by Total Cases")

add_top_country_table(
    top_cases,
    "total_cases",
    "Total Cases"
)

add_paragraph(
    "The comparison provides an overview of reported case "
    "counts across countries. Differences may also be "
    "influenced by population size, testing availability, "
    "and reporting practices."
)


# ==================================================
# 20. COVID-19 DEATHS ANALYSIS
# ==================================================

add_heading("11. COVID-19 DEATHS ANALYSIS")

add_paragraph(
    "The COVID-19 deaths analysis focuses on the cumulative "
    "number of reported deaths across different countries. "
    "The total_deaths column is used for the comparison."
)

add_paragraph(
    "The maximum available cumulative death value for each "
    "country is calculated and arranged in descending order."
)

add_subheading("Top 10 Countries by Total Deaths")

add_top_country_table(
    top_deaths,
    "total_deaths",
    "Total Deaths"
)

add_paragraph(
    "This analysis provides an overview of differences "
    "in reported death counts. The comparison does not "
    "independently explain the reasons for those differences."
)


# ==================================================
# 21. VACCINATION ANALYSIS
# ==================================================

add_heading("12. VACCINATION ANALYSIS")

add_paragraph(
    "Vaccination analysis examines the progress of COVID-19 "
    "vaccination across different countries. The dataset "
    "contains information about total vaccinations, people "
    "vaccinated, and people fully vaccinated."
)

add_subheading("12.1 FULL VACCINATION COUNT")

add_paragraph(
    "The people_fully_vaccinated column represents the "
    "reported number of people who completed the applicable "
    "primary vaccination schedule. The maximum available "
    "value for each country is used for comparison."
)

add_subheading("Top 10 Countries by Full Vaccination Count")

add_top_country_table(
    top_vaccinations,
    "people_fully_vaccinated",
    "Fully Vaccinated"
)

add_subheading("12.2 FULL VACCINATION RATE")

add_paragraph(
    "Vaccination rate provides a population-relative measure "
    "of vaccination coverage. The people_fully_vaccinated_per_hundred "
    "column is used to compare reported vaccination coverage."
)

add_subheading("Top 10 Countries by Full Vaccination Rate")

add_top_country_table(
    top_vaccination_rate,
    "people_fully_vaccinated_per_hundred",
    "Vaccination Rate"
)

add_paragraph(
    "Vaccination count and vaccination rate represent "
    "different measures. A country with a larger population "
    "may have a higher total vaccination count without "
    "having the highest vaccination coverage."
)


# ==================================================
# 22. GLOBAL DAILY CASES ANALYSIS
# ==================================================

add_heading("13. GLOBAL DAILY CASES ANALYSIS")

add_paragraph(
    "The global daily cases analysis examines changes "
    "in newly reported COVID-19 cases over time."
)

add_paragraph(
    "The World aggregate records are used for the global "
    "daily cases visualization. This avoids adding country-level "
    "records together and double-counting the same reported cases."
)

add_paragraph(
    "A line chart is used to represent the daily case trend. "
    "It helps identify periods with increases and decreases "
    "in reported cases."
)

add_paragraph(
    "Daily reported figures may be affected by reporting "
    "delays and later data revisions. Therefore, the trend "
    "should be interpreted as reported data."
)


# ==================================================
# 23. DATA VISUALIZATION
# ==================================================

add_heading("14. DATA VISUALIZATION")

add_paragraph(
    "Data visualization presents the results of the analysis "
    "through graphical representations. Matplotlib and "
    "Seaborn are used to create charts that make the "
    "identified patterns easier to understand."
)

add_subheading("14.1 TOP TEN COUNTRIES BY COVID-19 CASES")

add_paragraph(
    "A bar chart displays the ten countries with the highest "
    "reported cumulative COVID-19 cases."
)

add_chart(
    "top_10_cases.png",
    "Figure 14.1: Top 10 Countries by Total COVID-19 Cases."
)

add_subheading("14.2 TOP TEN COUNTRIES BY COVID-19 DEATHS")

add_paragraph(
    "A bar chart represents the ten countries with the highest "
    "reported cumulative COVID-19 deaths."
)

add_chart(
    "top_10_deaths.png",
    "Figure 14.2: Top 10 Countries by Total COVID-19 Deaths."
)

add_subheading("14.3 TOP TEN COUNTRIES BY FULL VACCINATION")

add_paragraph(
    "A bar chart displays the countries with the highest "
    "reported number of fully vaccinated people."
)

add_chart(
    "top_10_vaccinations.png",
    "Figure 14.3: Top 10 Countries by Full Vaccination Count."
)

add_subheading("14.4 GLOBAL DAILY CASES DISTRIBUTION")

add_paragraph(
    "A line chart represents the global daily reported "
    "COVID-19 cases over the available date range."
)

add_chart(
    "global_daily_cases.png",
    "Figure 14.4: Global Daily Reported COVID-19 Cases."
)


# ==================================================
# 24. KEY FINDINGS AND OBSERVATIONS
# ==================================================

add_heading("15. KEY FINDINGS AND OBSERVATIONS")

add_paragraph(
    "The following observations are identified through "
    "the project's data analysis:"
)

findings = []

findings.append(
    f"The dataset contains {len(df):,} records and "
    f"{len(df.columns)} columns."
)

findings.append(
    f"The dataset represents {country_count} countries "
    "or territories with individual country records."
)

findings.append(
    f"The available date range is from {start_date} "
    f"to {end_date}."
)

if not top_cases.empty:

    findings.append(
        f"{top_cases.iloc[0]['country']} has the highest "
        "maximum reported cumulative case count among "
        f"the countries analyzed, at "
        f"{top_cases.iloc[0]['total_cases']:,.0f}."
    )

if not top_deaths.empty:

    findings.append(
        f"{top_deaths.iloc[0]['country']} has the highest "
        "maximum reported cumulative death count among "
        f"the countries analyzed, at "
        f"{top_deaths.iloc[0]['total_deaths']:,.0f}."
    )

if not top_vaccinations.empty:

    findings.append(
        f"{top_vaccinations.iloc[0]['country']} has the highest "
        "maximum reported full vaccination count among "
        f"the countries analyzed, at "
        f"{top_vaccinations.iloc[0]['people_fully_vaccinated']:,.0f}."
    )

if not top_vaccination_rate.empty:

    findings.append(
        f"{top_vaccination_rate.iloc[0]['country']} has the "
        "highest maximum reported full vaccination rate "
        f"among the countries analyzed, at "
        f"{top_vaccination_rate.iloc[0]['people_fully_vaccinated_per_hundred']:.2f}%."
    )

if latest_world is not None:

    if pd.notna(latest_world.get("total_cases")):

        findings.append(
            f"The latest available World aggregate reports "
            f"{latest_world['total_cases']:,.0f} cumulative cases."
        )

    if pd.notna(latest_world.get("total_deaths")):

        findings.append(
            f"The latest available World aggregate reports "
            f"{latest_world['total_deaths']:,.0f} cumulative deaths."
        )

for number, finding in enumerate(findings, start=1):

    add_numbered_item(number, finding)

add_paragraph(
    "The visualizations make the identified patterns "
    "easier to understand and interpret. These findings "
    "provide a descriptive overview of the reported "
    "COVID-19 statistics."
)

add_paragraph(
    "The results depend on the completeness and reporting "
    "practices of the source dataset. They do not establish "
    "causal relationships."
)


# ==================================================
# 25. CONCLUSION
# ==================================================

add_heading("16. CONCLUSION")

add_paragraph(
    "The Global COVID-19 Data Analysis project demonstrates "
    "how Python can be used to explore, clean, analyze, and "
    "visualize a large real-world dataset."
)

add_paragraph(
    "Through data preprocessing and exploratory data analysis, "
    "meaningful patterns are identified in reported COVID-19 "
    "cases, deaths, vaccination counts, and global daily case trends."
)

add_paragraph(
    "The use of Pandas, NumPy, Matplotlib, and Seaborn makes "
    "the analysis more organized and effective. The generated "
    "charts provide a clear graphical representation of "
    "the analytical results."
)

add_paragraph(
    "Overall, this project provides practical experience "
    "in data analysis and improves understanding of data "
    "cleaning, statistical operations, and visualization "
    "techniques."
)


# ==================================================
# 26. FUTURE ENHANCEMENTS
# ==================================================

add_heading("17. FUTURE ENHANCEMENTS")

add_paragraph(
    "The project can be improved further by introducing "
    "additional analytical techniques and interactive features."
)

future_enhancements = [
    "Develop an interactive dashboard using Streamlit or Power BI.",
    "Perform population-adjusted comparisons of reported cases and deaths.",
    "Improve missing-value handling by distinguishing unavailable values from actual zero values.",
    "Include more detailed analysis of testing and hospital admission statistics.",
    "Compare vaccination coverage across different continents.",
    "Perform time-series analysis to study changes in reported cases.",
    "Create additional visualizations for better interpretation."
]

for number, item in enumerate(
    future_enhancements,
    start=1
):
    add_numbered_item(number, item)


# ==================================================
# 27. REFERENCES
# ==================================================

add_heading("18. REFERENCES")

references = [
    "Our World in Data - COVID-19 Data: https://ourworldindata.org/covid",
    "Python Documentation: https://docs.python.org/3/",
    "Pandas Documentation: https://pandas.pydata.org/docs/",
    "NumPy Documentation: https://numpy.org/doc/",
    "Matplotlib Documentation: https://matplotlib.org/stable/",
    "Seaborn Documentation: https://seaborn.pydata.org/"
]

for number, reference in enumerate(references, start=1):

    add_numbered_item(number, reference)


# ==================================================
# 28. GENERATE FINAL PDF
# ==================================================

document.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)


print("\n" + "=" * 55)
print("PROJECT REPORT GENERATED SUCCESSFULLY!")
print("=" * 55)

print("\nOutput File:")
print(OUTPUT_FILE)

print("\nDataset Records:", f"{len(df):,}")
print("Dataset Columns:", len(df.columns))
print("Countries / Territories:", country_count)

print("\nReport generation completed successfully!")
