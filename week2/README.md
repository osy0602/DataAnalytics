Results summary
Part 1 – Inspect the data
545 rows, 13 columns. No missing values, no duplicate rows, so no cleaning is needed.
Yes/no columns and furnishingstatus are text, so they would need to be encoded as numbers before modelling.
Variable types: bedrooms = discrete count, area = continuous, airconditioning = binary, furnishingstatus = ordered category (unfurnished < semi-furnished < furnished).
Question: Do homes in preferred areas tend to be both more expensive and larger?
A random sample of 50 rows is taken with df.sample(n=50, random_state=42). Before generalising to a whole city, we would need to know where, when and how the records were collected.
Part 2 – Summarise prices
Mean 4,766,729 · Median 4,340,000 · Range 11,550,000 · Sample SD 1,870,440 · Mode of bedrooms 3
The histogram is right-skewed. A few very expensive homes pull the mean above the median, so the median is the better typical price.
Air conditioning: no AC = 373 homes, yes AC = 172 homes. The overall mean (4.77M) is lower than the average of the two group means (5.10M) because the groups are different sizes.
Part 3 – Explore relationships
Scatterplot: each dot is one home. Larger homes tend to cost more. At a similar area, homes with AC are often more expensive.
Variance of area 4,709,512 · Variance of price 3.50 × 10¹² · Covariance 2,175,676,335
Pearson correlation r = 0.536 → a positive, moderate relationship.
Causal claim: AC homes are also larger (median area 6,000 vs 4,050), so the price gap is not caused by AC alone. Area and preferred area may explain part of it.
Part 4 – Prediction model

Inputs: area, bedrooms, bathrooms → target: price (regression). Split: 80/20, random_state=42.

Model	Test MAE
Baseline (train median 4,291,000)	1,763,904
Linear regression	1,265,276

Linear regression MSE: 2,750,040,479,309

Residuals for the first two test homes:

Home	Actual	Predicted	Residual
1	4,060,000	6,383,168	−2,323,168
2	6,650,000	6,230,250	419,750
L1 norm = |−2,323,168| + |419,750| = 2,742,918
L2 norm = √((−2,323,168)² + 419,750²) = 2,360,784

Conclusion: The model improved on the baseline. MAE dropped by about 499,000 (28%). One limitation is that it only uses three features, so it ignores factors like location and air conditioning, and it may not work well for homes from a different city or time.