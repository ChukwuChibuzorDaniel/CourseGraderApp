#08122026

def display_broad_sheet(number_of_subjects, class_size, students_record, class_list, students_average_performance, subject_averages, subjects_list, best_subject_average_index, best_subject_average, best_student_index, best_student):
    row_one= "STUDENT NAME"
    column = " "
    row_one_column_last = "STUDENT AVERAGE "
    row_one_column_others = ""

    print("=========== QUIZ GRADE REPORT ===========")
    for count_quiz_one in range(1):
        for count_quiz in range(number_of_subjects):
            row_one_column_others+=f"{subjects_list[count_quiz]:>8} "
    print(f"{row_one}  {row_one_column_others}  {row_one_column_last}")
    print("\n") 
    for count_one in range(class_size):
        row= " "
        for count_two in range(number_of_subjects):
            row+= f" {students_record[count_one][count_two]}  "
        print(f"{class_list[count_one]}      {row:>8}    {students_average_performance[count_one]:^8}", sep="\t")
    last_row= ""
    for average in subject_averages:
        last_row+= f" {average} "
    print("\n")
    print(f"SUBJECT AVERAGES {last_row:>8}", end="\n")
    print("===================***===================")
    print("\n")
    print(f"OVERALL BEST SUBJECT PERFORMANCE: {subjects_list[best_subject_average_index]}  (AVERAGE {best_subject_average})")
    print(f"OVERALL BEST STUDENT: {class_list[best_student_index]}  (BEST AVERAGE {best_student})\n")






