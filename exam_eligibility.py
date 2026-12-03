#7. A student may sit the final exam only with at least 45 internal marks and at least 80% attendance.
#  Ask for both values and print the result of each comparison, whether the student can sit the exam (and), 
# and whether they need to talk to the teacher (not / or). Do not use if.

internal_marks = float(input("Enter internal marks: "))
attendance = float(input("Enter attendance percentage: "))

# Comparison ko lagii if haru use nagarnii
marks_check = internal_marks >= 45
attendance_check = attendance >= 80

print("Marks requirement:", marks_check)
print("Attendance requirement:", attendance_check)

# Logical AND
can_sit_exam = marks_check and attendance_check
print("Can sit the final exam:", can_sit_exam)

# yaa aaba Logical NOT and OR laii use garni
need_to_talk = not marks_check or not attendance_check
print("Need to talk to teacher:", need_to_talk)

