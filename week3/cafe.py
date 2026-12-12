import pandas as pd

df = pd.read_csv("week3/cafe_deliveries.csv")
print(df.head())

# remove exact duplicate rows (order 106 appears twice)
df.drop_duplicates(inplace=True)

# strip spaces and convert to lowercase in string columns
str_cols = df.select_dtypes(include="object").columns
for c in str_cols:
    df[c] = df[c].str.strip().str.lower()

# convert distance_km to numbers; "unknown" becomes NaN
df["distance_km"] = pd.to_numeric(df["distance_km"], errors="coerce")

# keep only rows with both a valid distance and an observed delivery time
df.dropna(subset=["distance_km", "delivery_minutes"], inplace=True)

print("Rows remaining:", len(df))
print(df)

import numpy as np

delivery_times = df["delivery_minutes"].to_numpy()
print("Mean delivery time:", np.mean(delivery_times))
print("Median delivery time:", np.median(delivery_times))
# (index - mean) ** 2 and sum every element divided by n-1
# how much each value differs from the mean, squared, mean again
print("Sample variance:", np.var(delivery_times, ddof=1))
# square root of variance
print("Sample standard deviation:", np.std(delivery_times, ddof=1), "min")

import matplotlib.pyplot as plt

x = df["distance_km"]
y = df["delivery_minutes"]
plt.scatter(x, y)
plt.title("Delivery time vs distance")
plt.xlabel("Distance (km)")
plt.ylabel("Delivery time (minutes)")
plt.savefig("week3/delivery_time_vs_distance.png")
plt.show()
# longer distances generally go with longer delivery times
# Covariance -> 공분산, 두 값이 같이 움직이는가? 
print("Covariance:", np.cov(x, y)[0][1])
# Correlation -> 상관계수 공분산을 -1 ~ 1 의 범위로 변환 1일수록 강한 공분산
print("Correlation:", np.corrcoef(x, y)[0][1])
# the outcome of correlation is 0.99 -> this means very strong

X = np.array([[1, 1], [1, 2], [1, 2]])
w = np.array([[10], [3]])

# intercept = 10, slope = 3
# by hand: 10 + 3*1 = 13, 10 + 3*2 = 16, 10 + 3*2 = 16

print("Predictions:")
print(X @ w)

print("Shape of X:", X.shape)
print("Shape of X.T:", X.T.shape)
print("Shape of X @ w:", (X @ w).shape)

#Longer distances clearly go with longer delivery times. The covariance (38.33) is positive and Pearson's r is about 0.987, which means a very strong positive relationship. Even the longest order (15 km, 55 minutes) follows the same pattern. However, there are only 13 orders, so this is a pattern to explore further, not a proven rule.