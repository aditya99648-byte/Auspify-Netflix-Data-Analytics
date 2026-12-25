# Netflix Catalogue Analytics

**Auspify Technologies | Data Analysis Using Python Internship**

An end-to-end analytical project by **Aditya Kumar Singh**, exploring a historical Netflix catalogue of 8,807 titles. The project covers four selected internship tasks, from preparing a clean dataset to presenting interactive visual insights and a business-focused report.

**Python · Pandas · NumPy · Matplotlib · HTML/CSS/JavaScript · Jupyter**

## Project highlights

| Catalogue metric | Result |
| --- | ---: |
| Unique titles | 8,807 |
| Movies | 6,131 (69.62%) |
| TV shows | 2,676 (30.38%) |
| Distinct known country labels | 122 |
| Distinct genre labels | 42 |
| Duplicate show IDs after cleaning | 0 |

The data is a historical snapshot through September 2021. The counts describe the supplied catalogue and should not be interpreted as current streaming availability or audience demand.

## Project tasks

| Task | Objective | Results |
| --- | --- | --- |
| [01 – Data cleaning](Task_01_Data_Cleaning/) | Audit, standardize and validate the source data | [Cleaned CSV](Task_01_Data_Cleaning/outputs/netflix_cleaned.csv), [quality audit](Task_01_Data_Cleaning/outputs/data_quality_audit.csv) |
| [03 – Country-wise analysis](Task_03_Country_Analysis/) | Analyze country affiliations and content mix | [Country rankings](Task_03_Country_Analysis/outputs/country_rankings.csv), [top countries chart](Task_03_Country_Analysis/outputs/01_top_countries.png) |
| [05 – Content rating and genre](Task_05_Rating_Genre_Analysis/) | Compare ratings and multi-label genre classifications | [Rating distribution](Task_05_Rating_Genre_Analysis/outputs/rating_distribution.csv), [genre rankings](Task_05_Rating_Genre_Analysis/outputs/genre_rankings.csv), [dashboard](Task_05_Rating_Genre_Analysis/outputs/audience_dashboard.html) |
| [06 – Business insights](Task_06_Business_Insights/) | Combine the findings, historical trends and actionable hypotheses | [Business dashboard](Task_06_Business_Insights/outputs/business_dashboard.html), [final PDF report](Task_06_Business_Insights/outputs/Netflix_Business_Insights_Report.pdf) |

Each folder contains its analysis script, a Jupyter notebook, output tables, visualizations and documentation. The internship brief requires any four of six tasks. Content-type and release-trend analyses also appear in the final business report.

## Interactive dashboards

### Business intelligence

![Business dashboard showing movie filters and catalogue metrics](Task_06_Business_Insights/screenshots/04_browser_dashboard_filtered.webp)

[Country affiliations and historical trends screenshot](Task_06_Business_Insights/screenshots/05_browser_dashboard_geography_trends.webp)

### Rating and genre analysis

![Audience dashboard showing filtered TV show ratings and genre distributions](Task_05_Rating_Genre_Analysis/screenshots/03_browser_audience_filtered.webp)

The screenshots above were captured while running the dashboards locally in a browser. Both dashboards support content-type and release-period filters, category selection, and CSV exports. To interact with them, download the HTML files and open them locally or clone the repository. No API key or external JavaScript library is required.

## Analytical findings

- Movies constitute 69.62% of the historical catalogue.
- The United States leads recorded country affiliations (3,690), followed by India (1,046) and the United Kingdom (806).
- TV-MA is the most common rating (3,207 titles). International Movies is the leading genre label (2,752 titles).
- The snapshot contains the most titles from release year 2018 (1,147). Recorded additions peak in 2019 (2,016). The 2021 addition period is incomplete.
- Three misplaced runtime values were recovered from the rating column. Seven ratings and ten addition dates remain genuinely unknown.

## Reproduce the analysis

Clone the repository and run the analyses in dependency order:

```bash
git clone https://github.com/aditya99648-byte/Auspify-Netflix-Data-Analytics.git
cd Auspify-Netflix-Data-Analytics
python -m pip install -r requirements.txt
python run_all.py
```

This regenerates the cleaned dataset, analysis tables, plots, dashboards and PDF report. For individual tasks, run the corresponding `analysis.py`. For notebooks, install Jupyter and open `analysis.ipynb` in each task directory.

### Repository structure

```text
Task_01_Data_Cleaning/
Task_03_Country_Analysis/
Task_05_Rating_Genre_Analysis/
Task_06_Business_Insights/
shared/                 # Reusable analysis and dashboard code
run_all.py              # End-to-end pipeline
requirements.txt        # Python dependencies
VALIDATION_NOTES.md     # Validation results and limitations
```

## Dataset and methodology

Source: [Netflix Movies and TV Shows by Shivam Bansal (Kaggle)](https://www.kaggle.com/datasets/shivamb/netflix-shows). Kaggle lists this dataset under **CC0: Public Domain**. The supplied file matches the published file name, dimensions and historical snapshot. The original CSV is retained in Task 1; the processed CSV and data quality audit are included alongside it.

Country and genre fields can contain multiple labels. Each title counts once per label, so category totals can overlap. Unknown country labels are excluded from country rankings. Ratings describe content classification and cannot establish viewer demographics. Release year and catalogue addition year are analyzed separately.

## Quality checks and limitations

All four Python analyses and PDF generation executed successfully. Assertions reconcile rating and release totals with the 8,807 unique titles and preserve missing metadata. Dashboard filter logic was tested programmatically; the browser screenshots supplied by Aditya confirm the two dashboards display correctly with selected filters.

See [validation notes](VALIDATION_NOTES.md) for the complete set of checks. The findings are hypotheses for business investigation, with no subscriber, revenue, watch-time or market-specific rights data available.

## Author

**Aditya Kumar Singh** — BCA (Artificial Intelligence & Data Science), Poornima University.

[GitHub profile](https://github.com/aditya99648-byte)

*Acknowledgement: AI-assisted implementation and analysis using the supplied dataset. The project is an internship learning artifact; internship evaluation and certification remain subject to Auspify's verification.*
