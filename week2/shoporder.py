import pandas as pd

df = pd.read_csv("week2/shoporder.csv")

print(df.isnull().sum())