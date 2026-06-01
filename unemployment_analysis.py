import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# Plot unemployment rate
plt.figure(figsize=(10,5))
plt.plot(df[' Estimated Unemployment Rate (%)'])
plt.title("Unemployment Rate in India")
plt.xlabel("Records")
plt.ylabel("Unemployment Rate (%)")
plt.show()