score = 85
missing = None

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "Below C"

print("Grade:", grade)
if missing is None:
    print("Missing value")