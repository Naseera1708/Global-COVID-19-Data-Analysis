import os
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FIGURES_DIR = os.path.join(BASE_DIR, "outputs", "figures")

OUTPUT_FILE = os.path.join(
    FIGURES_DIR,
    "global_covid19_combined_dashboard.png"
)

# --------------------------------------------------
# 2. FIGURE FILES
# --------------------------------------------------

figure_files = [
    ("Top 10 Countries by Total COVID-19 Cases",
     "top_10_cases.png"),

    ("Top 10 Countries by Total COVID-19 Deaths",
     "top_10_deaths.png"),

    ("Top 10 Countries by Fully Vaccinated People",
     "top_10_vaccinations.png"),

    ("Global Daily COVID-19 Cases",
     "global_daily_cases.png")
]

# --------------------------------------------------
# 3. CHECK IMAGE FILES
# --------------------------------------------------

for title, filename in figure_files:
    image_path = os.path.join(FIGURES_DIR, filename)

    if not os.path.exists(image_path):
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

# --------------------------------------------------
# 4. CREATE COMBINED DASHBOARD
# --------------------------------------------------

fig, axes = plt.subplots(
    2, 2,
    figsize=(18, 13)
)

fig.suptitle(
    "GLOBAL COVID-19 DATA ANALYSIS",
    fontsize=22,
    fontweight="bold",
    y=0.98
)

# --------------------------------------------------
# 5. ADD FOUR FIGURES
# --------------------------------------------------

for ax, (title, filename) in zip(
    axes.flatten(), figure_files
):

    image_path = os.path.join(FIGURES_DIR, filename)

    image = mpimg.imread(image_path)

    ax.imshow(image)

    ax.set_title(
        title,
        fontsize=13,
        fontweight="bold",
        pad=12
    )

    ax.axis("off")

# --------------------------------------------------
# 6. ADJUST LAYOUT
# --------------------------------------------------

plt.tight_layout(
    rect=[0, 0, 1, 0.95],
    h_pad=3,
    w_pad=2
)

# --------------------------------------------------
# 7. SAVE COMBINED IMAGE
# --------------------------------------------------

plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.close()

print("\nCombined COVID-19 dashboard created successfully!")
print("Output saved at:")
print(OUTPUT_FILE)
