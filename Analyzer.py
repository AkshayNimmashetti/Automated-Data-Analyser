import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = """Age,Salary
25,50000
30,65000
,70000
35,80000
40,"""

with open('test_data.csv', 'w') as f:
    f.write(data)

def analyze_dataset(file_path):
    print("--- Loading Dataset ---")
    df = pd.read_csv(file_path)
    print(f"Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns\n")

    print("--- Handling Missing Values ---")
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].mean())
    print("Missing numeric values handled successfully.\n")

    print("--- Automated Statistical Analysis ---")
    print(df.describe(), "\n")

    print("--- Generating Optimized Visualizations ---")
    plt.figure(figsize=(10, 4))
    
    plt.subplot(1, 2, 1)
    plt.hist(df[numeric_cols[0]], bins=5, color='skyblue', edgecolor='black')
    plt.title(f'Distribution of {numeric_cols[0]}')
    
    if len(numeric_cols) >= 2:
        plt.subplot(1, 2, 2)
        plt.boxplot(df[numeric_cols[1]], patch_artist=True, boxprops=dict(facecolor='lightgreen'))
        plt.title(f'Boxplot of {numeric_cols[1]}')
        
    plt.tight_layout()
    plt.show()

analyze_dataset('test_data.csv')
