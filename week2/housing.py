# Pandas, matplotlib or seaborn and scikit-learn
import pandas as pd
import matplotlib.pyplot as plt
pd.set_option("display.float_format", "{:,.0f}".format)

#part 1 inspect the data
#load the csv.
df = pd.read_csv("week2/housing.csv")

#show first 5
print(df.head())
print("\nRows and columns count:", df.shape)
print("\nData types:")
# we need to clean the data, str yes/no to boolean
# unfurnished -> 0
# semi-furnished -> 1
# full-furnished -> 2

print(df.dtypes)
print("\nMissing values: ")
print(df.isna().sum())
print("\nDuplicated rows:", df.duplicated().sum())
#there are no missing values and no duplicated rows. we don't need to do any cleaning.

# Part 1.3 Random sample of 50 rows
sample_df = df.sample(n=50, random_state=42)

print("Sample shape:", sample_df.shape)

# quenstion is: Do homes in preferred areas tend to be both more expensive and larger?

# part 2.1 summary statistics

price = df['price']

print("Mean price:", price.mean())
print("Median price:", price.median())
print("Range: ", price.max() - price.min())
print("Sample standard deviation:", price.std())
print("Mod of bedrooms:", df['bedrooms'].mode()[0])

# part 2.2 price histogram

plt.hist(df["price"], bins=30, color="#63FFB0", edgecolor="white")

plt.axvline(df["price"].mean(), color="black", linestyle="--", label="Mean")
plt.axvline(df["price"].median(), color="gray", linestyle="-", label="Median")

plt.title("Distribution of house prices")
plt.xlabel("Price")
plt.ylabel("Number of homes")
plt.legend()
plt.tight_layout()
plt.savefig("week2/price_histogram.png")
plt.show()

# part 2.3 compare the two AC groups
ac_groups = df.groupby("airconditioning")["price"].agg(["count", "mean", "median"])
print(ac_groups)

overall_mean = df["price"].mean()
mean_of_means = ac_groups["mean"].mean()

print("\nOverall mean price:", overall_mean)
print("Average of the two group means:", mean_of_means)


# part 3.1 scatterplot (area vs price, coloured by AC)
plt.figure(figsize=(8, 5))

no_ac = df[df["airconditioning"] == "no"]
yes_ac = df[df["airconditioning"] == "yes"]

plt.scatter(no_ac["area"], no_ac["price"], color="#DD8452", alpha=0.6, label="No air conditioning")
plt.scatter(yes_ac["area"], yes_ac["price"], color="#4C72B0", alpha=0.6, label="Air conditioning")

plt.title("House price vs area")
plt.xlabel("Area")
plt.ylabel("Price")
plt.legend()
plt.tight_layout()
plt.savefig("week2/area_price_scatter.png")
plt.show()

# each dot is one house. x = area, y = price.
# colours let us compare homes with and without AC at a similar area.


# part 3.2 covariance and correlation
# 공분산 행렬 두 값이 같이 움직이는지 확인
# 분산값 = 평균에서 얼마나 떨어져있는지 제곱해서 평균
cov_matrix = df[["area", "price"]].cov()
print("\nCovariance matrix:")
print(cov_matrix)

var_area = cov_matrix.loc["area", "area"]
var_price = cov_matrix.loc["price", "price"]
cov_area_price = cov_matrix.loc["area", "price"]

print(f"\nVariance of area: {var_area:,.0f}")
print(f"Variance of price: {var_price:,.0f}")
print(f"Covariance (area, price): {cov_area_price:,.0f}")

corr = df["area"].corr(df["price"])
print(f"Pearson correlation: {corr:.3f}")
# positive covariance -> bigger houses tend to cost more.
# r is about 0.54 -> a positive, moderate relationship.


# part 3.3 evaluate a causal claim
# AC homes are more expensive, but this does not prove AC causes the higher price.
# AC homes might also be bigger or in preferred areas. check both:
print("\nMedian area by AC:")
print(df.groupby("airconditioning")["area"].median())

print("\nMedian price by preferred area and AC:")
#unstack() 2X2
print(df.groupby(["prefarea", "airconditioning"])["price"].median().unstack())


from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

# part 4.1 inputs and target
features = ["area", "bedrooms", "bathrooms"]
X = df[features]
y = df["price"]

print("\nFeature vector of first home [area, bedrooms, bathrooms]:", X.iloc[0].tolist())
# price is a continuous number -> regression task


# part 4.2 split the data (80% train, 20% test, shuffled)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("Train size:", len(X_train), "| Test size:", len(X_test))


# part 4.3 baseline: predict the training median for every test home
baseline_value = y_train.median()
baseline_pred = np.full(len(y_test), baseline_value)
baseline_mae = mean_absolute_error(y_test, baseline_pred)

print(f"\nBaseline prediction (train median): {baseline_value:,.0f}")
print(f"Baseline MAE: {baseline_mae:,.0f}")


# part 4.4 linear regression
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

lr_mae = mean_absolute_error(y_test, y_pred)
lr_mse = mean_squared_error(y_test, y_pred)

print(f"\nLinear regression MAE: {lr_mae:,.0f}")
print(f"Linear regression MSE: {lr_mse:,.0f}")

# first two test homes: actual, predicted, residual
residuals = []
for i in range(2):
    actual = y_test.iloc[i]
    predicted = y_pred[i]
    residual = actual - predicted
    residuals.append(residual)
    print(f"Test home {i + 1}: actual = {actual:,.0f}, predicted = {predicted:,.0f}, residual = {residual:,.0f}")

r1, r2 = residuals

# L1 norm = |r1| + |r2|
l1 = abs(r1) + abs(r2)
# L2 norm = sqrt(r1^2 + r2^2)
l2 = (r1 ** 2 + r2 ** 2) ** 0.5

print(f"\nL1 norm = |{r1:,.0f}| + |{r2:,.0f}| = {l1:,.0f}")
print(f"L2 norm = sqrt(({r1:,.0f})^2 + ({r2:,.0f})^2) = {l2:,.0f}")


# part 4.5 conclusion
improvement = baseline_mae - lr_mae
print(f"\nMAE improvement over baseline: {improvement:,.0f} ({improvement / baseline_mae:.1%})")
# the model improved on the baseline.
# MAE dropped from about 1.76 million to about 1.27 million (about 499,000, or 28% lower).
# limitation: it only uses 3 features, so it ignores things like location and AC,
# and it may not work well for homes from a different city or time.

from scipy import stats
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import RidgeCV, LassoCV

# extension 1 Welch two-sample t-test
# H0: mean price of homes with AC = mean price of homes without AC
t_stat, p_value = stats.ttest_ind(yes_ac["price"], no_ac["price"], equal_var=False)
print(f"\nWelch t-test: t = {t_stat:.2f}, p-value = {p_value:.2e}")
# p-value is very small (< 0.05) -> reject H0. the difference is unlikely to be chance.
# but we need to know the data is a random sample before generalising to all homes.


# extension 2 Ridge and Lasso (scaled inputs, penalty chosen by CV on train set)
alphas = np.logspace(-3, 6, 50)

ridge = make_pipeline(StandardScaler(), RidgeCV(alphas=alphas, cv=5))
ridge.fit(X_train, y_train)
ridge_mae = mean_absolute_error(y_test, ridge.predict(X_test))

lasso = make_pipeline(StandardScaler(), LassoCV(alphas=alphas, cv=5, random_state=42))
lasso.fit(X_train, y_train)
lasso_mae = mean_absolute_error(y_test, lasso.predict(X_test))

print(f"\nLinear regression test MAE: {lr_mae:,.0f}")
print(f"Ridge test MAE: {ridge_mae:,.0f} (alpha = {ridge[-1].alpha_:,.3f})")
print(f"Lasso test MAE: {lasso_mae:,.0f} (alpha = {lasso[-1].alpha_:,.3f})")
print("Lasso coefficients:", {f: round(float(c)) for f, c in zip(features, lasso[-1].coef_)})
# all three MAEs are almost the same (ridge is slightly worse) -> with only 3 features, regularisation barely changes anything.
# lasso did not set any coefficient to zero.