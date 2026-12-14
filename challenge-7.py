 # Student Grade Analyzer

name = input("Enter your name: ")

print("\nEnter marks for 5 subjects:")

total = 0

for i in range(1, 6):
    marks = int(input(f"Subject {i}: "))
    total += marks

average = total / 5

# Grade Logic
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

print(f"\nStudent Name: {name}")
print(f"Total Marks: {total}")
print(f"Average: {average}")
print(f"Grade: {grade}")