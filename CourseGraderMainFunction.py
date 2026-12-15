#08122026

from CourseGraderAppFunctions import*
 
choice="#"
while choice !="0":
    print("---***---WELCOME TO COURSE GRADER APPLICATION---***---")
    print('''
                1. Continue
                0. Exit
                                    ''')
    print("\n")
    choice = input("Select your choice: ")
    if choice == "1":
        students_record=[]
        class_size=set_class_size()
        print("DONE\n")
        number_of_subjects=set_number_of_subjects()
        print("DONE\n")
        subjects_list=collect_subjects_offered(number_of_subjects)
        class_list=collect_names_of_students(class_size)
        students_record=collect_scores(class_size, class_list, number_of_subjects, subjects_list, students_record)
        subject_averages=calulate_subject_averages(number_of_subjects, class_size, students_record)
        best_subject_average = max(subject_averages)
        best_subject_average_index= subject_averages.index(best_subject_average)
        students_average_performance=calculate_student_average_performances(class_size, number_of_subjects, students_record)
        best_student=max(students_average_performance)
        best_student_index=students_average_performance.index(best_student)
        display_broad_sheet(number_of_subjects, class_size, students_record, class_list, 
                    students_average_performance, subject_averages, subjects_list, best_subject_average_index,
                    best_subject_average, best_student_index, best_student)
    
print("BYE!")            


