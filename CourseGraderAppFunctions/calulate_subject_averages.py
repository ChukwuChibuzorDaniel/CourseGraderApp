#08122026
                    
def calulate_subject_averages(number_of_subjects, class_size, students_record):
    quiz_average_list=[]
    counter_one=0
    counter_two=1
    while counter_two<=number_of_subjects:
        quiz_sum=0
        quiz_average=0.0
        for student_index in range(0, class_size):
            for quiz_index_1 in range(counter_one, counter_two):
                quiz_sum+=students_record[student_index][quiz_index_1]
                quiz_average=f"{quiz_sum/class_size:.2f}"
        quiz_average_list.append(quiz_average)
        counter_one+=1
        counter_two+=1
    return quiz_average_list


