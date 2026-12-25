"""Generate a six-page evidence-led PDF report from the computed outputs."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shared.common import ROOT,T1,T3,T5,T6,output
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from xml.sax.saxutils import escape

def load(task,name): return json.loads((task/"outputs"/name).read_text(encoding="utf-8"))
Q=load(T1,"cleaning_summary.json"); C=load(T3,"country_summary.json"); A=load(T5,"audience_summary.json"); B=load(T6,"business_summary.json")
P=output(T6,"Netflix_Business_Insights_Report.pdf"); c=canvas.Canvas(str(P),pagesize=A4)
c.setTitle("Netflix Catalogue | Business Insights Report")
c.setAuthor("Aditya Kumar Singh - AI-assisted analytical project")
W,H=A4; M=44; CW=W-2*M
INK="#202838"; MUTED="#647185"; RED="#C72D3B"; TEAL="#39788C"; LIGHT="#F0F3F5"
def color(s): return HexColor(s)
def txt(x,y,s,size=11,weight="Helvetica",fill=INK):
    c.setFillColor(color(fill)); c.setFont(weight,size); c.drawString(x,y,s)
def para(x,y,s,width=CW,size=11,leading=15,fill=INK,bold=False):
    st=ParagraphStyle("p",fontName="Helvetica-Bold" if bold else "Helvetica",fontSize=size,leading=leading,textColor=color(fill),spaceAfter=0)
    p=Paragraph(s,st); _,h=p.wrap(width,1000); p.drawOn(c,x,y-h); return y-h
def page(page_num,section,title,subtitle):
    c.setFillColor(color(INK)); c.rect(0,H-20,W,20,fill=1,stroke=0)
    c.setFillColor(color(RED)); c.rect(0,H-20,90,20,fill=1,stroke=0)
    txt(M,H-49,"AUSPIFY TECHNOLOGIES  /  DATA ANALYSIS USING PYTHON",9,"Helvetica-Bold",RED)
    txt(M,H-73,section.upper(),10,"Helvetica-Bold",MUTED)
    y=para(M,H-85,escape(title),size=26,leading=29,bold=True)
    return para(M,y-9,escape(subtitle),size=11,leading=15,fill=MUTED)-22
def footer(n):
    c.setStrokeColor(color("#D9E0E6"));c.line(M,35,W-M,35)
    txt(M,21,"Aditya Kumar Singh  |  Historical Netflix catalogue snapshot",8,fill=MUTED)
    c.setFont("Helvetica-Bold",8);c.setFillColor(color(RED));c.drawRightString(W-M,21,f"{n:02d} / 06")
    c.showPage()
def kpi(x,y,w,label,value,detail):
    c.setFillColor(color(LIGHT));c.roundRect(x,y-80,w,80,7,fill=1,stroke=0)
    txt(x+12,y-19,label,9,"Helvetica-Bold",MUTED)
    txt(x+12,y-46,value,23,"Helvetica-Bold",INK)
    para(x+12,y-54,escape(detail),w-24,9,11,fill=MUTED)
def img(path,y,maxh=250):
    im=ImageReader(str(path)); iw,ih=im.getSize()
    scale=min(CW/iw,maxh/ih); w=iw*scale;h=ih*scale
    c.drawImage(im,M+(CW-w)/2,y-h,w,h,mask="auto")
    return y-h
def bullet(y,title,body):
    txt(M,y,title,11,"Helvetica-Bold",TEAL)
    return para(M,y-8,escape(body),size=10.5,leading=14)-20
def note(y,s):
    c.setFillColor(color(LIGHT)); p=Paragraph(escape(s),ParagraphStyle("note",fontName="Helvetica",fontSize=10,leading=13,textColor=color(MUTED)));_,h=p.wrap(CW-22,1000)
    c.roundRect(M,y-h-20,CW,h+20,6,fill=1,stroke=0);p.drawOn(c,M+11,y-h-10);return y-h-28

# 1: executive summary
y=page(1,"Executive brief","Netflix catalogue intelligence","Business insights report | Four selected internship tasks (1, 3, 5 and 6)")
gap=10; w=(CW-2*gap)/3
kpi(M,y,w,"CATALOGUE TITLES",f"{B['total_titles']:,}","One row per show ID")
kpi(M+w+gap,y,w,"MOVIES",f"{B['types'][0]['share_pct']:.1f}%","6,131 movie titles")
kpi(M+2*(w+gap),y,w,"TV SHOWS",f"{B['types'][1]['share_pct']:.1f}%","2,676 TV show titles")
y-=105
y=img(T6/"outputs/01_content_mix.png",y,235)-18
y=bullet(y,"Catalogue composition","Movies outnumber TV shows by approximately 2.29 to 1. Compare future acquisitions against the existing format mix, not viewing demand.")
y=bullet(y,"Origin and classifications","The United States leads with 3,690 country-affiliated titles. TV-MA is the most frequent rating (3,207 titles); International Movies is the leading genre label (2,752).")
y=note(y,"Scope: 8,807 catalogue records supplied by the user. Latest recorded date added is 25 September 2021. This report does not represent the current Netflix catalogue, actual audience behaviour, revenue or subscriptions.")
footer(1)

# 2: cleaning
y=page(2,"Task 1 | Data preparation","Clean data, honest uncertainty","All 8,807 source titles are retained; validation tests passed.")
kpi(M,y,w,"RAW NULL CELLS",f"{Q['raw_null_cells']:,}","Across 12 original columns")
kpi(M+w+gap,y,w,"REPAIRED DURATIONS","3","Recovered from rating field")
kpi(M+2*(w+gap),y,w,"DUPLICATES","0","Exact rows and show IDs")
y-=105
y=img(T1/"outputs/02_cleaning_comparison.png",y,240)-15
y=bullet(y,"Cleaning decisions","Trimmed whitespace, normalized country delimiters and rating/type labels; moved 66, 74 and 84 minute values to duration, set corresponding ratings to Unknown.")
y=bullet(y,"Preserved missingness","Unknown replaces missing categorical metadata. Ten missing addition dates remain blank; derived year and month stay blank. No dates or ratings were guessed.")
y=note(y,"Output: 8,807 rows and 17 columns. Five derived fields support downstream analysis: year/month added, primary genre, duration value and duration unit.")
footer(2)

# 3: geography
y=page(3,"Task 3 | Geographic catalogue","Country affiliations reveal concentration","Counts are unique title-country relationships, not market availability.")
kpi(M,y,w,"COUNTRY LABELS",str(C["distinct_countries"]),"Known distinct labels")
kpi(M+w+gap,y,w,"MULTI-COUNTRY",f"{C['multi_country_titles']:,}","Titles with >1 affiliation")
kpi(M+2*(w+gap),y,w,"UNKNOWN COUNTRY",f"{C['unknown_country_titles']:,}","9.44% of all titles")
y-=105
y=img(T3/"outputs/01_top_countries.png",y,270)-14
y=bullet(y,"Largest affiliations","United States: 3,690 titles (41.9% of all titles); India: 1,046 (11.9%); United Kingdom: 806 (9.2%). Shares overlap because titles may have several country labels.")
y=bullet(y,"Format differences","India has 962 movies and 84 TV shows. Japan has 119 movies and 199 TV shows. Investigate country-format gaps with market-specific demand and rights data.")
footer(3)

# 4: ratings & genre
y=page(4,"Task 5 | Audience classifications","Ratings and genre labels","Rating and genre distributions are descriptive classifications, not observed audience demand.")
y=img(T5/"outputs/01_ratings.png",y,245)-7
y=img(T5/"outputs/02_genres.png",y,245)-13
y=para(M,y,"<b>TV-MA and TV-14 account for 60.9% of all titles.</b> TV-MA is the leading rating in both formats. International Movies leads the 42 genre labels, followed by Dramas and Comedies. The 19,323 title-genre relationships overlap; totals must not be summed as unique titles.",size=10.5,leading=14)
footer(4)

# 5: trends
y=page(5,"Task 6 | Historical EDA","Release and addition trends differ","Release year is not the same as the year a title was added to Netflix.")
y=img(T6/"outputs/02_release_trend.png",y,235)-6
y=img(T6/"outputs/03_additions_trend.png",y,235)-15
y=para(M,y,"<b>2018 is the peak release year</b> (1,147 titles in the snapshot); 2019 is the peak addition year (2,016 titles). Additions declined to 1,879 in 2020. The 1,498 additions in 2021 cover only the available period through September, so no full-year comparison is made. Ten titles lack addition dates.",size=10.5,leading=14)
footer(5)

# 6: recommendations
y=page(6,"Task 6 | Executive recommendations","Actions and validation plan","Use catalogue indicators to formulate hypotheses. Validate them with current business data before changing strategy.")
y=bullet(y,"1. Test format balance","Movies account for 69.6% of titles; evaluate underserved TV-show segments. KPI: incremental viewing hours, acquisition cost and retention by format.")
y=bullet(y,"2. Evaluate regional content opportunities","Compare country-format mixes, especially India, Japan and South Korea, against local viewing and licensing rights. KPI: regional watch hours, localization cost and completion rates.")
y=bullet(y,"3. Assess classification and genre coverage","TV-MA and TV-14 dominate the historical selection. Test family-oriented and niche genres using age-appropriate demand, engagement and licensing metrics.")
y=bullet(y,"4. Establish a data-quality control","Monitor country completeness (90.6% in this snapshot), rating completeness (99.9%) and malformed durations. Require unique show IDs and tracked metadata exceptions.")
y=bullet(y,"5. Separate release trends from sourcing","Track new releases and catalogue additions separately. Median movie length is 98 minutes; median TV show length is one season. Monitor format-specific KPIs, not pooled durations.")
y=note(y,"Limitations: historical, static snapshot; no user activity, subscriptions, financials, removal dates or verified market availability. Multi-country and multi-genre totals overlap. The 2021 addition year is incomplete.")
y=para(M,y-6,"<b>Data and reproducibility:</b> supplied netflix_titles.csv; Auspify Data Analysis Using Python task brief, pages 5-12. Python/Pandas cleaning, aggregation and Matplotlib charts; standalone interactive HTML dashboards. All figures are generated from the supplied dataset.",size=9.5,leading=13,fill=MUTED)
footer(6)
c.save()
print(f"Created {P}")
