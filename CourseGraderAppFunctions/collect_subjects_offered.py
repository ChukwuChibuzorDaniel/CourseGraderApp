#08122026
from .validate_subject_name import validate_subject_name




def collect_subjects_offered(number_of_subjects):
    list_of_subjects=[]
    for index in range(number_of_subjects):
        key=False
        while key==False:
            subject_name = input(f"Enter approved subjects offered: ").title()
            print("\n")
            key=validate_subject_name(subject_name)
            if key==False:
                continue
            else:
                print(f"SAVED! {number_of_subjects-1-index} Subject(s) remaining")
                break
        list_of_subjects.append(subject_name)
    return list_of_subjects


