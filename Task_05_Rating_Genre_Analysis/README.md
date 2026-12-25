# Task 5 — Content Rating & Genre Analysis
## Objective
Explore content classification and audience-targeting hypotheses, compare movie/TV rating profiles, and create interactive visualizations.
## Workflow
Count ratings (one per title); split multi-label genre fields, deduplicate title-genre pairs, summarize shares and compare ratings/genres by content type. Build an offline dashboard with release-period and content-type filters plus summary export.
## Findings
- TV-MA: 3,207 (36.41%); TV-14: 2,160 (24.53%); combined 60.94% of all titles.
- Both movies and TV shows have TV-MA as the leading rating.
- 42 distinct genre labels and 19,323 title-genre relationships. International Movies (2,752), Dramas (2,427) and Comedies (1,674) lead.
- 7 unknown ratings are retained.
## Interpretation
Consider testing underserved content classifications with real viewing data. Catalogue metadata does not reveal actual viewer demographics, engagement, or preferences.
## Deliverables
Rating distributions, type crossover table, genre rankings, individual genre affiliations, three charts and `outputs/audience_dashboard.html`. Run `python Task_05_Rating_Genre_Analysis/analysis.py` after Task 1. 
