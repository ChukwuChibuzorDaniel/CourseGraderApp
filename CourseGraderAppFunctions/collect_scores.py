#08122026
from .check_valid_scores import check_valid_scores
from .validate_digit_input import validate_digit_input
    
def collect_scores(class_size, class_list, number_of_subjects, subjects_list, students_record):
    print("\n")
    print("======COMPUTE SCORES FOR EACH STUDENT CORRECTLY======")
    for student in range(0, class_size):
        score_list=[]
        print("\n")
        print(f"------Student Name: {class_list[student].upper()}------")
        
        for counter in range(0, number_of_subjects):
            key=False
            while key==False:
                score=input(f"{subjects_list[counter].upper()}: ")
                key=validate_digit_input(score)
                if key==False:
                    continue
                else:
                    score=int(score)
                    key=check_valid_scores(score)
                    if key==False:
                        continue
                    else:
                        score_list.append(score)
                        break
        students_record.insert(student, score_list)
    return students_record
                    

