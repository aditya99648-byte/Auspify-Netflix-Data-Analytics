"""Optional: render local result pages and capture real browser screenshots."""
import json
import os
from pathlib import Path
import pandas as pd
from playwright.sync_api import sync_playwright
from shared.common import T1,T3,T5,T6

def evidence(task,title,subtitle,chart,table):
    html=f"""<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'>
<title>{title}</title><style>
body{{margin:0;font-family:system-ui,sans-serif;background:#f3f4f6;color:#202838}}header{{background:#202838;color:white;padding:24px 5%;border-bottom:5px solid #c72d3b}}h1{{margin:4px 0;font-size:32px}}p{{margin:6px 0;color:#647185}}header p{{color:#c9d0db}}main{{max-width:1170px;margin:24px auto;padding:0 20px}}.row{{display:grid;grid-template-columns:1fr;gap:18px}}section{{padding:18px;border:1px solid #dfe4e9;border-radius:12px;background:white}}img{{width:100%;display:block;max-width:930px;margin:auto}}table{{width:100%;border-collapse:collapse;text-align:right;font-size:14px}}th,td{{padding:9px 13px;border-bottom:1px solid #dfe4e9}}th:first-child,td:first-child{{text-align:left}}th{{background:#f1f3f5}}h2{{font-size:20px;margin:0 0 12px}}
</style><header><small>AUSPIFY TECHNOLOGIES  /  DATA ANALYSIS USING PYTHON</small><h1>{title}</h1><p>{subtitle}</p></header>
<main><div class='row'><section><h2>Analysis output</h2><img src='{chart}' alt='Analysis chart'></section><section><h2>Detailed results</h2>{table}</section></div><p>Historical catalogue data through September 2021. Prepared for Aditya Kumar Singh.</p></main></html>"""
    path=task/"outputs"/"results.html";path.write_text(html,encoding="utf-8");return path

q=pd.read_csv(T1/"outputs/data_quality_audit.csv")
q=q[q.raw_nulls.gt(0)]
t1=evidence(T1,"Task 1 | Data cleaning and preparation","8,807 titles retained • 3 misplaced durations repaired • validation PASS","02_cleaning_comparison.png",q.to_html(index=False))
rank=pd.read_csv(T3/"outputs/country_rankings.csv").head(10)
t3=evidence(T3,"Task 3 | Country-wise content analysis","122 known country labels • 7,976 titles with country metadata • multi-label counts","01_top_countries.png",rank.to_html(index=False))
plans=[(T1,t1),(T3,t3),(T5,T5/"outputs/audience_dashboard.html"),(T6,T6/"outputs/business_dashboard.html")]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"),args=["--no-sandbox"])
    for task,path in plans:
        page=browser.new_page(viewport={"width":1440,"height":1000},device_scale_factor=1)
        errors=[];page.on("pageerror",lambda error:errors.append(str(error)))
        page.goto(path.resolve().as_uri(),wait_until="load")
        if task in [T5,T6]:
            assert page.locator("#kpis").inner_text().find("8,807")>=0
            page.select_option("#type","TV Show")
            assert "2,676" in page.locator("#status").inner_text()
            page.screenshot(path=str(task/"screenshots/02_tv_show_filter.png"),full_page=True,animations="disabled")
            page.select_option("#period","2020")
            assert "2,676 /" not in page.locator("#status").inner_text()
            page.click("#reset")
            assert "8,807 / 8,807" in page.locator("#status").inner_text()
            with page.expect_download() as info:
                page.click("#export")
            assert info.value.suggested_filename.endswith(".csv")
            page.set_viewport_size({"width":390,"height":844})
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"),"Mobile layout overflow"
            page.set_viewport_size({"width":1440,"height":1000})
        assert not errors,errors
        page.screenshot(path=str(task/"screenshots/01_completed_results.png"),full_page=True,animations="disabled")
        page.close()
        print("Browser verified and screenshot captured:",task.name)
    browser.close()
