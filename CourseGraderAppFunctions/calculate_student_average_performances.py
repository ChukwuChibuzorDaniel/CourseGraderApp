#08122026

def calculate_student_average_performances(class_size, number_of_subjects, students_record):
    student_average_list=[]
    for student_index in range(0, class_size):
        student_total_score=0
        student_average_score=0.0
        count=0
        for quiz_index_2 in range(number_of_subjects):
            student_total_score+=students_record[student_index][quiz_index_2]
            student_average_score=f"{student_total_score/class_size:.2f}"
            count+=1
        student_average_list.append(student_average_score)
    print("\n")
    return student_average_list


