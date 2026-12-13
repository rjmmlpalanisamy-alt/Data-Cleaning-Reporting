
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("dataset/data.csv")

print("ORIGINAL DATA")
print(df)

# Data Cleaning
print("\nRemoving Duplicate Records...")
df.drop_duplicates(inplace=True)

print("Handling Missing Values...")
df.fillna(df.mean(numeric_only=True), inplace=True)

# Save Cleaned Data
df.to_csv("output/cleaned_data.csv", index=False)

print("\nCLEANED DATA")
print(df)

# Generate Report
with open("output/report.txt", "w") as file:
    file.write("DATA CLEANING REPORT\n")
    file.write("====================\n")
    file.write(f"Total Records: {len(df)}\n")
    file.write(f"Total Columns: {len(df.columns)}\n")
    file.write(f"Duplicate Records: Removed\n")
    file.write(f"Missing Values: Handled\n")
    file.write("\nCleaned Data Summary:\n")
    file.write(df.describe(include="all").to_string())

# Data Visualization
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Department")
plt.title("Department-wise Employee Count")
plt.xlabel("Department")
plt.ylabel("Employee Count")
plt.savefig("output/report.png")
plt.show()

print("\nData Cleaning Completed Successfully!")
print("Report Generated Successfully!")
