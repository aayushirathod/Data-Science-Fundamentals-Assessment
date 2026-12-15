# Descriptive statistics using Python's standard library
import statistics

marks = [65, 70, 70, 75, 80, 90]

print("Mean:", statistics.mean(marks))
print("Median:", statistics.median(marks))
print("Mode:", statistics.mode(marks))
print("Population variance:", statistics.pvariance(marks))
print("Population standard deviation:", statistics.pstdev(marks))
