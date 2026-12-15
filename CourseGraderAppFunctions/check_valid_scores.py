#08122026

def check_valid_scores(score):
    if 0<=score<=100:
        return True
    else:
        print(f"{score} is OUT OF RANGE!")
        print("Score MUST be between 0 and 100!")
        return False
    
    

