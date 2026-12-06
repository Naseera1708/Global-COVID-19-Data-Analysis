# Global COVID-19 Data Analysis

## Project Overview

The Global COVID-19 Data Analysis project focuses on exploring and analyzing worldwide COVID-19 data to identify trends and patterns in reported cases, deaths, and vaccination progress.

The project uses Python libraries to clean, analyze, and visualize COVID-19 data obtained from Our World in Data.

## Project Objectives

- Understand and explore the global COVID-19 dataset.
- Identify countries with the highest reported COVID-19 cases.
- Analyze reported COVID-19 deaths across countries.
- Examine global vaccination progress.
- Identify trends in daily reported COVID-19 cases.
- Handle missing values and prepare the dataset for analysis.
- Generate meaningful insights using data visualization.
- Present the findings through charts and summary reports.

## Dataset Source

**Our World in Data – COVID-19 Data**

Dataset link:
https://ourworldindata.org/covid

The project uses the `compact.csv` dataset downloaded from the Our World in Data COVID-19 data page.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Visual Studio Code
- GitHub

## Project Structure

```text
Global-COVID-19-Data-Analysis/
│
├── data/
│   ├── raw/
│   │   └── compact.csv
│   │
│   └── processed/
│       └── cleaned_covid_data.csv
│
├── outputs/
│   ├── figures/
│   ├── dataset_summary.txt
│   ├── analysis_summary.txt
│   ├── covid19_insights.txt
│   └── key_findings.txt
│
├── scripts/
│   ├── explore_data.py
│   ├── clean_data.py
│   ├── analyze_data.py
│   ├── visualize_data.py
│   ├── generate_insights.py
│   └── generate_findings.py
│
├── documentation/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Project Workflow

### 1. Data Collection
Downloaded the COVID-19 dataset from Our World in Data.

### 2. Data Exploration
Examined the dataset structure, column names, missing values, and duplicate records.

### 3. Data Cleaning
Prepared the dataset for analysis by handling data types, duplicate records, and missing values.

### 4. Data Analysis
Analyzed COVID-19 cases, deaths, and vaccination information across different countries.

### 5. Data Visualization
Created graphical representations to understand the distribution and trends in the dataset.

### 6. Insight Generation
Generated summary reports and key findings based on the analysis.

## Visualizations

The project generates the following visualizations:

- Top 10 countries by total COVID-19 cases.
- Top 10 countries by total COVID-19 deaths.
- Top 10 countries by full vaccination count.
- Global daily COVID-19 cases trend.

The generated charts are stored in the `outputs/figures/` directory.

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### Step 2: Navigate to the Project Folder

```bash
cd Global-COVID-19-Data-Analysis
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Download the Dataset

Download `compact.csv` from the Our World in Data COVID-19 data page and place it inside:

```text
data/raw/
```

### Step 7: Run the Python Scripts

Run the scripts in the following order:

```bash
python scripts/explore_data.py
python scripts/clean_data.py
python scripts/analyze_data.py
python scripts/visualize_data.py
python scripts/generate_insights.py
python scripts/generate_findings.py
```

## Expected Results

After successful execution, the project generates:

- Dataset summary.
- Cleaned COVID-19 dataset.
- Data analysis summaries.
- COVID-19 trend visualizations.
- Country-wise comparisons.
- Key findings and insights.

## Conclusion

This project demonstrates how Python-based data analysis techniques can be used to explore large real-world datasets and identify meaningful patterns.

Through data cleaning, statistical analysis, and visualization, the project provides an overview of global COVID-19 cases, deaths, and vaccination progress.

## Author

**Naseera Parveen M Y**

B.Tech – Artificial Intelligence and Data Science  
Sri Sairam Engineering College  
Chennai, Tamil Nadu
