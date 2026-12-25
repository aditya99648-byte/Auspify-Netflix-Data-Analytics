"""Run the four internship tasks in dependency order."""
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent
for task in ["Task_01_Data_Cleaning","Task_03_Country_Analysis","Task_05_Rating_Genre_Analysis","Task_06_Business_Insights"]:
    print(f"\n=== {task} ===",flush=True)
    subprocess.run([sys.executable,str(ROOT/task/"analysis.py")],check=True,cwd=ROOT)
subprocess.run([sys.executable,str(ROOT/"Task_06_Business_Insights"/"make_report.py")],check=True,cwd=ROOT)
print("\nAll analyses and the PDF report regenerated.")
