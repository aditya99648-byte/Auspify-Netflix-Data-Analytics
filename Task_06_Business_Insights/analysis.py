"""Task 6: end-to-end EDA, historical patterns, dashboard and executive summary."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shared.common import *
from shared.dashboard import write_dashboard

def main():
    df=load_clean()
    types=count_rank(df.type.value_counts(),"type")
    types["share_pct"]=(types.titles/len(df)*100).round(2)
    types.to_csv(output(T6,"content_type_summary.csv"),index=False)
    releases=pd.crosstab(df.release_year,df.type).reindex(columns=["Movie","TV Show"],fill_value=0)
    releases["total"]=releases.sum(axis=1)
    releases.to_csv(output(T6,"releases_by_year.csv"))
    additions=pd.crosstab(df.year_added,df.type).reindex(columns=["Movie","TV Show"],fill_value=0)
    additions["total"]=additions.sum(axis=1)
    additions["yoy_pct"]=additions.total.pct_change().mul(100).round(2)
    # Last calendar year is partial: no full-year YoY comparison.
    additions.loc[additions.index.max(),"yoy_pct"]=np.nan
    additions.to_csv(output(T6,"additions_by_year.csv"))
    durations=df.groupby("duration_unit").duration_value.agg(["count","min","median","mean","max"]).round(2)
    durations.to_csv(output(T6,"duration_summary.csv"))
    country=explode_tags(df,"country","country_name")
    genres=explode_tags(df,"listed_in","genre")
    country_rank=count_rank(country.groupby("country_name").show_id.nunique(),"country")
    genre_rank=count_rank(genres.groupby("genre").show_id.nunique(),"genre")
    ratings=count_rank(df.rating.value_counts(),"rating")
    summary={"total_titles":len(df),"types":types.to_dict("records"),
      "release_year_range":[int(df.release_year.min()),int(df.release_year.max())],
      "date_added_range":[df.date_added.min().strftime("%Y-%m-%d"),df.date_added.max().strftime("%Y-%m-%d")],
      "unknown_date_added":int(df.date_added.isna().sum()),"unknown_country":int(df.country.eq("Unknown").sum()),
      "peak_release_year":int(releases.total.idxmax()),"peak_release_count":int(releases.total.max()),
      "peak_addition_year":int(additions.total.idxmax()),"peak_addition_count":int(additions.total.max()),
      "additions_2018":int(additions.loc[2018,"total"]),"additions_2019":int(additions.loc[2019,"total"]),
      "additions_2020":int(additions.loc[2020,"total"]),"additions_2021_partial":int(additions.loc[2021,"total"]),
      "median_movie_minutes":float(durations.loc["minutes","median"]),"median_tv_seasons":float(durations.loc["seasons","median"]),
      "top_countries":country_rank.head(5).to_dict("records"),"top_genres":genre_rank.head(5).to_dict("records"),
      "top_ratings":ratings.head(5).to_dict("records")}
    assert releases.total.sum()==len(df)
    assert additions.total.sum()+summary["unknown_date_added"]==len(df)
    save_json(summary,output(T6,"business_summary.json"))
    horizontal(types.set_index("type").titles,"Movies dominate the catalogue","Historical title count by format.",output(T6,"01_content_mix.png"),top=2)
    trend(df,"release_year","Release dates skew toward recent years","Release year of titles in this snapshot; 2000–2021 shown.",output(T6,"02_release_trend.png"),first=2000)
    trend(df,"year_added","Catalogue additions rise through 2019","Year added to Netflix; 2021 is partial, unknown dates excluded.",output(T6,"03_additions_trend.png"),first=2010)
    horizontal(country_rank.set_index("country").titles,"Country affiliations","Top 10; multi-country titles counted once per country.",output(T6,"04_country_overview.png"),top=10)
    horizontal(genre_rank.set_index("genre").titles,"Genre distribution","Top 10 labels; multi-label totals overlap.",output(T6,"05_genre_overview.png"),top=10,color=BLUE)
    write_dashboard(df,output(T6,"business_dashboard.html"),mode="business")
    print(json.dumps(summary,indent=2))
    return summary

if __name__=="__main__": main()
