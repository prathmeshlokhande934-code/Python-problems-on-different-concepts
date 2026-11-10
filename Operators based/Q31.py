# Take total students and number of students per group.Calculate the number of complete groups and remaning students.

total_students=int(input("Enter the total number of students:"))
num_of_student_per_group=int(input("Enter the number of students per group:"))

if num_of_student_per_group>0:
    num_of_groups_can_form=total_students//num_of_student_per_group
    remanining_students=total_students%num_of_student_per_group

    print(f"Number of groups can form {num_of_groups_can_form} and remaining students are {remanining_students}.")
else:
    print("Stdents per group must be grather than zero.")
