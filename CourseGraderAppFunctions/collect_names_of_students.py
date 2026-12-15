#08122026
from .validate_fullname import validate_fullname

def collect_names_of_students(class_size):
    names_of_students=[]
    for index in range(class_size):
        key=False
        while key==False:
            name = input(f"Enter the full names of ALL candidates: ").title()
            print("\n")
            key=validate_fullname(name)
            if key==False:
                continue
            else:
                print(f"SAVED! {class_size-1-index} candidate(s) remaining")
                break
        names_of_students.append(name)
    return names_of_students
    

