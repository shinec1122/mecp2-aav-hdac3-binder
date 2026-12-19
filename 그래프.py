import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load the CSV file
file_path = 'prodigy_binder_results (1).csv'
df = pd.read_csv(file_path)
print("Dataframe shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nData:")
print(df.to_string(index=False))
print("\nSummary statistics:")
print(df.describe())