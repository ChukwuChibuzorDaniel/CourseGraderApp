#08122026
from .validate_digit_input import validate_digit_input


def set_number_of_subjects():
    key=False
    while key == False:   
        number_of_quizes_taken=input("Number of subjects offered: ")
        key=validate_digit_input(number_of_quizes_taken)
    number_of_quizes_taken=int(number_of_quizes_taken)
    return number_of_quizes_taken


