import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import os

input_path = "download/EpiFoodChemicalDatabase.csv"
output_path = "brick/data.parquet"

def build_brick():
    print("Reading CSV...")
    df = pd.read_csv(input_path)
    
    # Clean column names
    # df.columns = [c.strip().replace(' ', '_').replace('/', '_').replace('-', '_').lower() for c in df.columns]
    
    print(f"Columns: {df.columns.tolist()}")
    print(f"Shape: {df.shape}")
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    print("Writing Parquet...")
    df.to_parquet(output_path, index=False)
    print("Done.")

if __name__ == "__main__":
    build_brick()
