#Problem: Assign a letter grade based on a student's score:
#  A (90-100), B (80-89), C (70-79), D (60-69), F (below 60).

score = 98
# if 90 <= score <=100:
#     grade = "A"
# elif 80 <= score <=89:
#     grade = "B"
# elif 70 <= score <= 79:
#     grade = "C"
# elif 60 <= score <= 69:
#     grade = "D"
# else:
#     grade = "E"
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "E"
print("Grade:",grade)