# Q3
subjects = ["Nepali", "English", "Maths", "Science", "Computer"]

grade_point = 0
count_ng = 0

for subject in subjects:
    marks = float(input(f"Enter marks for {subject}:"))

    if marks >=90:
        grade = "A+"
        point = 4.0

    elif marks >=80:
        grade = "A"
        point = 3.6

    elif marks >= 70:
        grade = "B+"
        point = 3.2

    elif marks >= 60:
        grade = "B"
        point = 2.8

    elif marks >= 50:
        grade = "C+"
        point = 2.4

    elif marks >= 40:
        grade = "C"
        point = 2.0

    elif marks >= 35:
        grade = "D"
        point = 1.6

    else:
        grade = "NG"
        point = 0.0

    count_ng += 1      #ng count ko lagii 1 laii add gareko 

    grade_point += point    #point laii chaii define gareko tyo grade point ma add gareko 

    print(f"Grade{grade} Point{point}\n")





#     subjects = ["Nepali", "English", "Maths", "Science", "Computer"]

# # Step 2 setup: Start trackers at 0 before the loop
# total_gp = 0.0
# ng_count = 0

# # Step 1: Loop over the 5 subjects
# for subject in subjects:
#     marks = float(input(f"Enter marks for {subject}: "))

#     if marks >= 90:
#         grade, gp = "A+", 4.0
#     elif marks >= 80:
#         grade, gp = "A", 3.6
#     elif marks >= 70:
#         grade, gp = "B+", 3.2
#     elif marks >= 60:
#         grade, gp = "B", 2.8
#     elif marks >= 50:
#         grade, gp = "C+", 2.4
#     elif marks >= 40:
#         grade, gp = "C", 2.0
#     elif marks >= 35:
#         grade, gp = "D", 1.6
#     else:
#         grade, gp = "NG", 0.0
#         ng_count += 1      # Step 2: Count NG subjects

#     total_gp += gp         # Step 2: Add up grade points
#     print(f"{subject} -> Grade: {grade}, Grade Point: {gp}\n")

# # --- LOOP ENDS HERE (No indentation from here down!) ---

# # Step 3: Calculate GPA (total grade points ÷ number of subjects)
# gpa = total_gp / len(subjects)

# # Step 4: Check for NG first, otherwise print GPA and overall grade
# print("--- Final Result ---")
# if ng_count > 0:
#     print("Student is Not Graded (NG).")
# else:
#     if gpa >= 3.6:
#         overall_grade = "A+"
#     elif gpa >= 3.2:
#         overall_grade = "A"
#     elif gpa >= 2.8:
#         overall_grade = "B+"
#     elif gpa >= 2.4:
#         overall_grade = "B"
#     elif gpa >= 2.0:
#         overall_grade = "C+"
#     elif gpa >= 1.6:
#         overall_grade = "C"
#     else:
#         overall_grade = "D"

#     print(f"GPA: {gpa:.2f}")
#     print(f"Overall Grade: {overall_grade}")


