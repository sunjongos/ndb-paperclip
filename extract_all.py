import pandas as pd
import json

file_path = r"C:\Users\USER\OneDrive\바탕 화면\AIagent_antigravity\temp_scenario.xlsx"

# Read all sheets
try:
    all_sheets = pd.read_excel(file_path, sheet_name=None)
    output_file = r"C:\Users\USER\OneDrive\바탕 화면\AIagent_antigravity\full_scenarios_extracted.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        for sheet_name, df in all_sheets.items():
            f.write(f"\n{'='*50}\n")
            f.write(f"SHEET NAME: {sheet_name}\n")
            f.write(f"{'='*50}\n")
            # Drop empty columns/rows to clean up output
            df = df.dropna(how='all', axis=0) # drop empty rows
            df = df.dropna(how='all', axis=1) # drop empty cols
            
            # Write row by row for readability
            for index, row in df.iterrows():
                row_text = []
                for val in row:
                    if pd.notna(val):
                        # Clean up newlines for cleaner view
                        cleaned_val = str(val).replace('\n', ' ').strip()
                        row_text.append(cleaned_val)
                if row_text:
                    f.write(" | ".join(row_text) + "\n")
    print("SUCCESS: Extracted all sheets to full_scenarios_extracted.txt")
except Exception as e:
    print(f"FAILED: {e}")
