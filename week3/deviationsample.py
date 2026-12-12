numbers = [2,4,6,8,10]
n = len(numbers)

mean = sum(numbers) / n

sum_squared_diffrence = 0

for number in numbers:
    difference = number - mean
    sum_squared_diffrence += difference ** 2

population_variance = sum_squared_diffrence / n
sample_variance = sum_squared_diffrence / (n - 1) 

print("Mean:", mean)
print("Population Variance:", population_variance)
print("Sample Variance:", sample_variance)