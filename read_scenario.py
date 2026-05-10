import pandas as pd
import sys

excel_path = r"C:\Users\USER\OneDrive\바탕 화면\CRM\시니리오\KT ACen 보이스봇_남양주 백병원 아웃바운드 시나리오(완전 최종안 12.2).xlsx"
output_path = r"C:\Users\USER\OneDrive\바탕 화면\AIagent_antigravity\extracted_scenario.txt"

try:
    xl = pd.ExcelFile(excel_path)
    with open(output_path, "w", encoding="utf-8") as f:
        for sheet in xl.sheet_names:
            f.write(f"\n{'='*50}\n")
            f.write(f"SHEET: {sheet}\n")
            f.write(f"{'='*50}\n")
            df = xl.parse(sheet).fillna("")
            f.write(df.to_string())
            f.write("\n")
    print(f"Successfully extracted to {output_path}")
except Exception as e:
    print(f"Error: {e}")
