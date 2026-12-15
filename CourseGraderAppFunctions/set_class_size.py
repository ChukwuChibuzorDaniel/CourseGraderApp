#08122026
from .validate_digit_input import validate_digit_input

    
def set_class_size():
    key=False
    while key == False:
        number_of_students_enrolled=input("Number of students enrolled: ")
        key=validate_digit_input(number_of_students_enrolled)
    number_of_students_enrolled=int(number_of_students_enrolled)
    return number_of_students_enrolled
    

