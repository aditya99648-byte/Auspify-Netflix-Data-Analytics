"""Task 5: rating distributions, multi-label genres, type comparisons, interactive dashboard."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shared.common import *
from shared.dashboard import write_dashboard

def main():
    df=load_clean()
    ratings=count_rank(df.rating.value_counts(),"rating")
    ratings["share_pct"]=(ratings.titles/len(df)*100).round(2)
    ratings.to_csv(output(T5,"rating_distribution.csv"),index=False)
    cross=pd.crosstab(df.rating,df.type).reindex(columns=["Movie","TV Show"],fill_value=0)
    cross["total"]=cross.sum(axis=1)
    for t in ["Movie","TV Show"]:
        cross[f"{t}_share_within_type_pct"]=(cross[t]/int(df.type.eq(t).sum())*100).round(2)
    cross.sort_values("total",ascending=False).to_csv(output(T5,"ratings_by_type.csv"))
    genres=explode_tags(df,"listed_in","genre")
    rank=count_rank(genres.groupby("genre").show_id.nunique(),"genre")
    rank["share_of_titles_pct"]=(rank.titles/len(df)*100).round(2)
    rank.to_csv(output(T5,"genre_rankings.csv"),index=False)
    genre_mix=pd.crosstab(genres.genre,genres.type).reindex(columns=["Movie","TV Show"],fill_value=0)
    genre_mix.to_csv(output(T5,"genres_by_type.csv"))
    genres.to_csv(output(T5,"title_genre_affiliations.csv"),index=False)
    assert ratings.titles.sum()==len(df)
    summary={"titles":len(df),"rating_categories_including_unknown":len(ratings),
      "known_ratings":int(df.rating.ne("Unknown").sum()),"genres":len(rank),
      "genre_title_affiliations":len(genres),"top_ratings":ratings.head(6).to_dict("records"),
      "top_genres":rank.head(10).to_dict("records"),
      "top_movie_rating":df[df.type.eq("Movie")].rating.value_counts().idxmax(),
      "top_tv_rating":df[df.type.eq("TV Show")].rating.value_counts().idxmax()}
    save_json(summary,output(T5,"audience_summary.json"))
    horizontal(ratings.set_index("rating").titles,"Catalogue rating distribution","All titles; unknown retained as a separate category.",output(T5,"01_ratings.png"),top=12)
    horizontal(rank.set_index("genre").titles,"Most frequent genre labels","Titles may appear in multiple genres.",output(T5,"02_genres.png"),top=10,color=BLUE)
    stacked(cross[["Movie","TV Show"]],"Ratings by content type","Counts by rating; each title has exactly one rating category.",output(T5,"03_ratings_by_type.png"),top=12)
    write_dashboard(df,output(T5,"audience_dashboard.html"),mode="audience")
    print(json.dumps(summary,indent=2))
    return summary

if __name__=="__main__": main()
