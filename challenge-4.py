# Student Attendance Tracker using Dictionary

attendance = {}

# 1. Ask how many students are in the class
n = int(input("Enter number of students: "))

# 2, 3, 4. Enter name, status and store in dictionary
for i in range(n):
    name = input("Enter student name: ")
    status = input(f"{name}: ").upper()  # P for Present, A for Absent
    attendance[name] = status

print("\n", attendance)

# 5. Count present and absent students
present_count = 0
absent_count = 0

for status in attendance.values():
    if status == "P":
        present_count += 1
    else:
        absent_count += 1

# 6. Calculate attendance percentage
percentage = (present_count / n) * 100

print(f"\nPresent students: {present_count}")
print(f"Absent students: {absent_count}")
print(f"Attendance percentage: {percentage}%")

# Bonus Challenge: Display names of all absent students
print("\nAbsent Students Names:")
for name, status in attendance.items():
    if status == "A":
        print(name)