"""Self-contained interactive HTML dashboard; no external libraries or network."""
import json
from pathlib import Path
import pandas as pd

def write_dashboard(df, path, mode="business"):
    data=[]
    for r in df.itertuples(index=False):
        data.append([r.type, int(r.release_year), None if pd.isna(r.year_added) else int(r.year_added),
                     r.rating, r.country.split(", "), r.listed_in.split(", ")])
    title="Audience & content intelligence" if mode=="audience" else "Netflix catalogue intelligence"
    markup=Path(__file__).with_name("dashboard_template.html").read_text(encoding="utf-8")
    payload=json.dumps(data,ensure_ascii=True,separators=(",",":")).replace("</","<\\/")
    markup=markup.replace("__TITLE__",title).replace("__MODE__",mode).replace("__DATA__",payload)
    path.write_text(markup,encoding="utf-8")
