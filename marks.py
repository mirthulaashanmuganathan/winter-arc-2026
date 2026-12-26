# Part 1: input
name = input("Your name: ")
marks = []
subjects = ["Tamil", "English", "Maths", "Science", "Social"]
for subject in subjects:
    marks.append(float(input(f"Marks for {subject} (out of 100): ")))
# Part 2: calculation
total = sum(marks)
average = total / 5

if average >= 90:
    grade = "O"
elif average >= 75:
    grade = "A"
elif average >= 50:
    grade = "B"
else:
    grade = "F"
# Part 3: result
print("Name:", name)
print("Total:", total)
print("Average:", average)
print("Grade:", grade)
