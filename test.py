import pandas as pd
import re
import os

csv_file = r"D:\NSE\downloads\option-chain-ED-NIFTY-18-Nov-2025.csv" 
excel_file = "cleaned_output.xlsx"

clean_rows = []

with open(csv_file, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if "CALL" in line.upper() or "PUT" in line.upper():
            continue
        if line == "":
            continue
        line = re.sub(r",+", ",", line)
        line = line.replace('"', '')
        cols = line.split(",")

        clean_rows.append(cols)
        
df = pd.DataFrame(clean_rows)
df.to_excel(excel_file, index=False)
os.startfile(excel_file)

print("DONE — cleaned_output.xlsx opened successfully!")
