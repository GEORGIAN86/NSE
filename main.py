from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time, random, os, pandas as pd, subprocess

download_path = os.path.join(os.getcwd(), "D:\NSE\downloads")
os.makedirs(download_path, exist_ok=True)

options = webdriver.ChromeOptions()
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
options.add_argument("--disable-blink-features=AutomationControlled")

options.add_experimental_option("prefs", {
    "download.default_directory": download_path,
    "download.prompt_for_download": False,
    "safebrowsing.enabled": True
})

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

time.sleep(random.uniform(1.2, 2.7))
driver.get("https://www.nseindia.com/option-chain")

wait = WebDriverWait(driver, 2)
time.sleep(random.uniform(2.0, 3.5))
try:
    btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Accept')]")))
    time.sleep(random.uniform(0.5, 1.5))
    btn.click()
except:
    pass

time.sleep(random.uniform(2.5, 4.5))
try:
    download_btn = wait.until(EC.element_to_be_clickable((By.ID, "downloadOCTable")))
    time.sleep(random.uniform(0.8, 1.5))
    download_btn.click()
    print("hi")
except:
    driver.quit()
    exit()

time.sleep(random.uniform(4.5, 6.5))
driver.quit()

import pandas as pd
import re
import os

csv_file = r"D:\NSE\downloads\option-chain-ED-NIFTY-18-Nov-2025.csv" 
csv_file 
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


# Sub PerformDataVisualization()

#     Dim vbaShell As Object

#     Set vbaShell = VBA.CreateObject("Wscript.Shell")
#     vbaShell.Run """C:\Program Files\Python311\""" & """D:\NSE\main.py"""

# End Sub


# time to refresh -> 