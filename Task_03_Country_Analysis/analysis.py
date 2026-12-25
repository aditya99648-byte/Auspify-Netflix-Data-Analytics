"""Task 3: clean and explode country affiliations, aggregate and rank titles."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shared.common import *

def main():
    df=load_clean()
    countries=explode_tags(df,"country","country_name")
    ranking=count_rank(countries.groupby("country_name").show_id.nunique(),"country")
    ranking.insert(0,"rank",range(1,len(ranking)+1))
    ranking["share_of_all_titles_pct"]=(ranking.titles/len(df)*100).round(2)
    mix=countries.groupby(["country_name","type"]).show_id.nunique().unstack(fill_value=0).reindex(columns=["Movie","TV Show"],fill_value=0)
    ranking=ranking.merge(mix.rename_axis("country").reset_index(),on="country",how="left")
    ranking.to_csv(output(T3,"country_rankings.csv"),index=False)
    countries.to_csv(output(T3,"title_country_affiliations.csv"),index=False)
    counts=countries.groupby("show_id").country_name.nunique()
    known=int(counts.size); multi=int(counts.gt(1).sum())
    assert known+df.country.eq("Unknown").sum()==len(df)
    summary={"titles":len(df),"known_country_titles":known,"unknown_country_titles":int(len(df)-known),
      "distinct_countries":len(ranking),"country_title_affiliations":len(countries),
      "multi_country_titles":multi,"top_10":ranking.head(10).to_dict("records")}
    save_json(summary,output(T3,"country_summary.json"))
    horizontal(ranking.set_index("country").titles,"Top countries by catalogue affiliation",
      "One title can count in multiple countries; unknown excluded.",output(T3,"01_top_countries.png"),top=10)
    stacked(mix,"Content mix across top countries","Counts use unique titles within each country.",
      output(T3,"02_country_content_mix.png"),top=10)
    print(json.dumps(summary,indent=2))
    return summary

if __name__=="__main__": main()
