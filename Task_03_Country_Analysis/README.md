# Task 3 — Country-Wise Netflix Content Analysis
## Objective
Analyze country affiliations, rank countries, compare their catalogue mixes and generate business insights.
## Workflow
Read Task 1 cleaned data; split country labels into individual rows, strip whitespace, remove duplicate title-country pairs, exclude Unknown. Group by country and content type and rank by unique title count. Shares use the full catalogue denominator; labels overlap.
## Findings
- 122 distinct known country labels, 7,976 titles with known country, 831 unknown (9.44%).
- 10,012 title-country affiliations; 1,315 titles have multiple country labels.
- United States leads (3,690), then India (1,046), United Kingdom (806).
- India: 962 movies / 84 TV shows. Japan: 119 movies / 199 TV shows. Investigate format-specific gaps with actual regional demand and rights data.
## Deliverables
Country rankings, title-country detail, summary JSON, country ranking and stacked format charts. Run `python Task_03_Country_Analysis/analysis.py` after Task 1.
**Limit:** countries are content affiliations, not where subscribers can watch the title.
