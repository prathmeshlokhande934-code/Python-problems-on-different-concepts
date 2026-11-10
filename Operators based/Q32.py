# Take total chocolates and number of students.Calculate chocolates each student receives and remaining chocolates.

total_chocolates=int(input("Enter total number of chocolates:"))
total_students=int(input("Enter total number of students:"))

choco_count_per_std=total_chocolates//total_students
rem_choco=total_chocolates%total_students

print(f"There will be {choco_count_per_std} per students and {rem_choco} are remaning.")


