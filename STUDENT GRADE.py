student_mark=int(input("Enter the student mark:"))
if student_mark>90 and student_mark<=100:
    print("'A' grade")
elif student_mark>80 and student_mark<=90:
    print("'B' grade")
elif student_mark>60 and student_mark<=80:
    print("'C' grade")
elif student_mark>=35 and student_mark<=60:
    print("'D' grade")
else:
    print("FAIL")


