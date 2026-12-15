# Conditions, loops, and functions
score = 78

if score >= 70:
    print("Result: Good performance")
else:
    print("Result: Needs improvement")

print("Numbers from 1 to 5:")
for number in range(1, 6):
    print(number)

def calculate_percentage(obtained, total):
    if total == 0:
        return 0
    return (obtained / total) * 100

print("Calculated percentage:", calculate_percentage(390, 500))
