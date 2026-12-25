"""Shared paths, charts and reusable analysis helpers."""
from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
T1 = ROOT / "Task_01_Data_Cleaning"
T3 = ROOT / "Task_03_Country_Analysis"
T5 = ROOT / "Task_05_Rating_Genre_Analysis"
T6 = ROOT / "Task_06_Business_Insights"
RAW = T1 / "data" / "netflix_titles.csv"
CLEAN = T1 / "outputs" / "netflix_cleaned.csv"
RED = "#C72D3B"
BLUE = "#39788C"
INK = "#222A38"
MUTED = "#657183"
BG = "#ffffff"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.labelcolor":INK,
    "xtick.color":MUTED,"ytick.color":INK,"axes.edgecolor":"#DEE4EA","axes.titlesize":17,
    "axes.titleweight":"bold","text.color":INK,"figure.facecolor":BG,"axes.facecolor":BG,
    "axes.spines.top":False,"axes.spines.right":False,"axes.spines.left":False,
    "axes.axisbelow":True,"savefig.facecolor":BG})

def output(task, name):
    path = task / "outputs" / name
    path.parent.mkdir(parents=True,exist_ok=True)
    return path

def save_json(obj, path):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")

def load_clean():
    return pd.read_csv(CLEAN, parse_dates=["date_added"])

def explode_tags(df, field, name, exclude_unknown=True):
    """Each title counts once per non-blank label; multi-label totals exceed title counts."""
    e = df[["show_id","type",field]].copy()
    e[name] = e[field].fillna("Unknown").str.split(",")
    e = e.drop(columns=field).explode(name)
    e[name] = e[name].str.strip()
    e = e[e[name].ne("")]
    if exclude_unknown:
        e = e[e[name].ne("Unknown")]
    return e.drop_duplicates(["show_id",name])

def count_rank(series, label):
    return series.rename("titles").rename_axis(label).reset_index().sort_values(
        ["titles",label],ascending=[False,True]).reset_index(drop=True)

def save_plot(fig,path):
    fig.savefig(path,dpi=165,bbox_inches="tight",pad_inches=.18)
    plt.close(fig)

def horizontal(data, title, subtitle, path, color=RED, x_label="Titles", top=12):
    data = data.head(top).sort_values()
    fig,ax = plt.subplots(figsize=(9.3,5.0))
    bars=ax.barh(data.index,data.values,color=color,height=.68)
    ax.bar_label(bars,labels=[f"{v:,}" for v in data.values],padding=5,fontsize=10)
    ax.set_xlim(0,max(data.values)*1.20 if len(data) else 1)
    ax.set_xlabel(x_label)
    ax.grid(axis="x",alpha=.18)
    fig.suptitle(title,x=.02,y=.99,ha="left",va="top",fontsize=18,fontweight="bold")
    fig.text(.02,.90,subtitle,ha="left",va="top",fontsize=10,color=MUTED)
    fig.tight_layout(rect=[.0,.01,1,.83])
    save_plot(fig,path)

def stacked(pivot,title,subtitle,path,top=12,percent=False):
    pivot=pivot.reindex(columns=["Movie","TV Show"],fill_value=0)
    pivot=pivot.loc[pivot.sum(axis=1).sort_values(ascending=False).head(top).index][::-1]
    if percent:
        pivot=pivot.div(pivot.sum(axis=1),axis=0)*100
    fig,ax=plt.subplots(figsize=(9.3,5.0))
    ax.barh(pivot.index,pivot["Movie"],color=RED,label="Movie",height=.68)
    ax.barh(pivot.index,pivot["TV Show"],left=pivot["Movie"],color=BLUE,label="TV show",height=.68)
    ax.legend(loc="lower right",frameon=False,ncol=2)
    ax.set_xlabel("Share within category (%)" if percent else "Titles")
    ax.grid(axis="x",alpha=.18)
    if percent: ax.set_xlim(0,100)
    fig.suptitle(title,x=.02,y=.99,ha="left",va="top",fontsize=18,fontweight="bold")
    fig.text(.02,.90,subtitle,ha="left",va="top",fontsize=10,color=MUTED)
    fig.tight_layout(rect=[0,.01,1,.83])
    save_plot(fig,path)

def trend(df, field, title, subtitle, path, first=None,last=None):
    data=df.dropna(subset=[field]).groupby([field,"type"]).size().unstack(fill_value=0)
    if first is not None: data=data[data.index>=first]
    if last is not None: data=data[data.index<=last]
    data=data.reindex(range(int(data.index.min()),int(data.index.max())+1),fill_value=0)
    fig,ax=plt.subplots(figsize=(9.3,4.6))
    for col,color in [("Movie",RED),("TV Show",BLUE)]:
        ax.plot(data.index,data[col],color=color,linewidth=2.5,marker="o",markersize=3,label=col)
    ax.grid(axis="y",alpha=.22)
    ax.set_xlabel("Year"); ax.set_ylabel("Titles")
    ax.legend(frameon=False)
    fig.suptitle(title,x=.02,y=.99,ha="left",va="top",fontsize=18,fontweight="bold")
    fig.text(.02,.90,subtitle,ha="left",va="top",fontsize=10,color=MUTED)
    fig.tight_layout(rect=[0,.01,1,.83])
    save_plot(fig,path)
