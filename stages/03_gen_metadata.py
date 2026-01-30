import pandas as pd
import json

df = pd.read_parquet("brick/data.parquet")
columns = []

for col in df.columns:
    col_def = {
        "name": col,
        "titles": col,
        "datatype": "string" if df[col].dtype == 'object' else "integer" if 'int' in str(df[col].dtype) else "number"
    }
    
    if col == "SMILES":
        col_def["propertyUrl"] = "http://semanticscience.org/resource/CHEMINF_000018"
        col_def["required"] = True
    elif col == "InChI":
        col_def["propertyUrl"] = "http://semanticscience.org/resource/CHEMINF_000113"
    elif col == "InChIKey":
        col_def["propertyUrl"] = "http://semanticscience.org/resource/CHEMINF_000059"
    elif col == "Name":
        col_def["required"] = True
    elif col in ["DNMT1", "HDAC1", "Total Targets"]: # Add more mappings if needed
        col_def["dc:description"] = f"Activity/Count for {col}"
    
    columns.append(col_def)

print(json.dumps(columns, indent=2))
