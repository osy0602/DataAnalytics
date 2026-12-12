# Q1
numbers = [6,3,3,2,2]
n = len(numbers)
mean = sum(numbers) / n

sum_squared_diffrence = 0

for num in numbers:
    difference = num - mean
    sum_squared_diffrence += difference ** 2
print("Numbers:", numbers)
print("Mean:", mean)
print("Population Standard Deviation:", (sum_squared_diffrence / n) ** 0.5)

#Q2
numbers = [2,4,7,9,10]
n = len(numbers)
mean = sum(numbers) / n
sum_squared_diffrence = 0

for num in numbers:
    difference = num - mean
    sum_squared_diffrence += difference ** 2
print("Numbers:", numbers)
print("Mean:", mean)
print("Sample Standard Deviation:", (sum_squared_diffrence / (n - 1)) ** 0.5)

#Q3

number = [1,2,1]
number_plus_4 = [num + 4 for num in number]
print(number_plus_4)
n = len(numbers)
mean = sum(numbers) / n
mean_4 = sum(number_plus_4) / n

sum_squared_diffrence = 0
sum_squared_diffrence_4 = 0

for i in range(n):
    difference = numbers[i] - mean
    sum_squared_diffrence += difference ** 2
    difference_4 = number_plus_4[i] - mean_4
    sum_squared_diffrence_4 += difference_4 ** 2

print("Numbers:", numbers)
print("Mean:", mean)
print("Population Standard Deviation:", (sum_squared_diffrence / n) ** 0.5)
print("Numbers (plus 4):", number_plus_4)
print("Mean (plus 4):", mean_4)
print("Population Standard Deviation (plus 4):", (sum_squared_diffrence_4 / n) ** 0.5)

height = [174, 186, 165, 173, 180, 182, 175, 178, 163, 185]
n = len(height)
mean = sum(height) / n
sum_squared_diffrence = 0

for num in height:
    difference = num - mean
    sum_squared_diffrence += difference ** 2

print("Height:", height)
print("Mean:", mean)
print("Population Standard Deviation:", (sum_squared_diffrence / n) ** 0.5)