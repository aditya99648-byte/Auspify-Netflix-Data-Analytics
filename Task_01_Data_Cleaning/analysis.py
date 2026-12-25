"""Task 1: load, inspect, clean, validate and export the catalogue."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shared.common import *

def main():
    raw = pd.read_csv(RAW)
    df = raw.copy()
    df.columns = df.columns.str.strip().str.lower()
    text_cols=df.select_dtypes(include="object").columns
    for c in text_cols:
        df[c]=df[c].astype("string").str.strip().replace("",pd.NA)
    exact_duplicates=int(df.duplicated().sum())
    df=df.drop_duplicates().copy()
    duplicate_ids=int(df.show_id.duplicated().sum())
    df=df.drop_duplicates("show_id").reset_index(drop=True)

    # Repair only when the duration is demonstrably misplaced.
    misplaced=df.rating.str.fullmatch(r"\d+\s+min",na=False)&df.duration.isna()&df.type.eq("Movie")
    repairs=df.loc[misplaced,["show_id","title","rating","duration"]].copy()
    repairs["corrected_duration"]=repairs["rating"]
    repairs["corrected_rating"]="Unknown"
    repairs.to_csv(output(T1,"rating_duration_repairs.csv"),index=False)
    df.loc[misplaced,"duration"]=df.loc[misplaced,"rating"]
    df.loc[misplaced,"rating"]=pd.NA

    df["type"]=df.type.str.casefold().map({"movie":"Movie","tv show":"TV Show"})
    df["rating"]=df.rating.str.upper()
    def clean_labels(value):
        if pd.isna(value): return pd.NA
        labels=list(dict.fromkeys(part.strip() for part in value.split(",") if part.strip()))
        return ", ".join(labels) if labels else pd.NA
    old_country=df.country.copy()
    df["country"]=df.country.map(clean_labels).astype("string")
    countries_standardized=int(old_country.fillna("").ne(df.country.fillna("")).sum())
    df["listed_in"]=df.listed_in.map(clean_labels).astype("string")
    for c in ["director","cast","country","rating"]:
        df[c]=df[c].fillna("Unknown")
    df["date_added"]=pd.to_datetime(df.date_added,format="%B %d, %Y",errors="coerce")
    df["release_year"]=pd.to_numeric(df.release_year,errors="coerce").astype("Int64")
    df["year_added"]=df.date_added.dt.year.astype("Int64")
    df["month_added"]=df.date_added.dt.month.astype("Int64")
    df["primary_genre"]=df.listed_in.str.split(",").str[0].str.strip()
    dur=df.duration.str.extract(r"^(\d+)\s+(min|Seasons?)$")
    df["duration_value"]=pd.to_numeric(dur[0],errors="coerce").astype("Int64")
    df["duration_unit"]=dur[1].map({"min":"minutes","Season":"seasons","Seasons":"seasons"})

    allowed_ratings={"TV-MA","TV-14","TV-PG","R","PG-13","TV-Y7","TV-Y","PG","TV-G","NR","G","TV-Y7-FV","NC-17","UR","Unknown"}
    assert df.show_id.notna().all() and df.show_id.is_unique
    assert not df.duplicated().any()
    assert set(df.type)=={"Movie","TV Show"}
    assert set(df.rating).issubset(allowed_ratings)
    assert df.duration_value.notna().all() and df.duration_value.gt(0).all()
    assert df.loc[df.type.eq("Movie"),"duration_unit"].eq("minutes").all()
    assert df.loc[df.type.eq("TV Show"),"duration_unit"].eq("seasons").all()
    assert len(raw)-exact_duplicates-duplicate_ids==len(df)

    df.to_csv(CLEAN,index=False,date_format="%Y-%m-%d")
    quality=pd.DataFrame({"raw_nulls":raw.isna().sum(),"clean_nulls":df[raw.columns].isna().sum(),
        "clean_unknown_labels":[int(df[c].eq("Unknown").sum()) for c in raw.columns]})
    quality.index.name="column"
    quality.to_csv(output(T1,"data_quality_audit.csv"))
    summary={"raw_rows":len(raw),"clean_rows":len(df),"raw_columns":len(raw.columns),
      "clean_columns":len(df.columns),"raw_null_cells":int(raw.isna().sum().sum()),
      "remaining_null_cells_original_columns":int(df[raw.columns].isna().sum().sum()),
      "remaining_null_cells_all_columns":int(df.isna().sum().sum()),
      "raw_exact_duplicates":exact_duplicates,"raw_duplicate_ids_after_exact_removal":duplicate_ids,
      "corrected_misplaced_durations":int(misplaced.sum()),"country_strings_standardized":countries_standardized,
      "missing_date_added":int(df.date_added.isna().sum()),"unknown_rating":int(df.rating.eq("Unknown").sum()),
      "unknown_country":int(df.country.eq("Unknown").sum()),"unknown_director":int(df.director.eq("Unknown").sum()),
      "unknown_cast":int(df.cast.eq("Unknown").sum()),"validation":"PASS"}
    save_json(summary,output(T1,"cleaning_summary.json"))
    horizontal(quality.raw_nulls[quality.raw_nulls.gt(0)].sort_values(ascending=False),
      "Missing fields in the raw dataset","Null cells by column before cleaning",output(T1,"01_missing_values.png"),top=10)
    q=quality.loc[quality.raw_nulls.gt(0)].sort_values("raw_nulls")
    fig,ax=plt.subplots(figsize=(9.3,4.8))
    y=np.arange(len(q))
    a=ax.barh(y-.18,q.raw_nulls,color=RED,height=.34,label="Raw null cells")
    b=ax.barh(y+.18,q.clean_unknown_labels+q.clean_nulls,color=BLUE,height=.34,label="Remaining unknown / null")
    ax.set_yticks(y,q.index); ax.bar_label(a,padding=3,fontsize=9);ax.bar_label(b,padding=3,fontsize=9)
    ax.set_xlim(0,q.raw_nulls.max()*1.25);ax.legend(frameon=False,loc="lower right")
    ax.set_xlabel("Cells");ax.grid(axis="x",alpha=.18)
    fig.suptitle("Cleaning preserves genuine uncertainty",x=.02,y=.99,ha="left",va="top",fontweight="bold",fontsize=18)
    fig.text(.02,.90,"Unknown labels are not newly observed data; three durations were recovered.",fontsize=10,color=MUTED,va="top")
    fig.tight_layout(rect=[0,0,1,.83]); save_plot(fig,output(T1,"02_cleaning_comparison.png"))
    print(json.dumps(summary,indent=2))
    return df

if __name__=="__main__": main()
