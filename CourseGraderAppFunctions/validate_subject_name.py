#08122026

def validate_subject_name(subject_name):
    reject_bucket=["0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
                ".", ",", "?", "!", ":", ";", "'", "_", "…",       
                "(", ")", "[", "]", "{", "}", "<", ">",           
                "/", "|", "~", "`", "@", "#", "$", "%", "^", "&", "*", "+", "=",       
                "¢", "£", "¥", "€", "₧", "±", "×", "÷", "π", "Σ", "α", "°", "µ",             
                "©", "®", "™", "§", "¶", "•", "–", "—", "†", "‡", "‰", "¡", "¿",       
                 "←", "↑", "→", "↓", "↔", "♥", "♦", "♣", "♠", "♪", "♫", '"', "\\"]
    if subject_name=="":
        print("You can't submit an empty field")
        return False
    elif subject_name[-1]==" " or subject_name[0]==" ":
        print("Invalid subject name: Too many spaces!")
        return False
    elif subject_name.isdigit():
        print("Subject names cannot be numbers. \n INVALID INPUT ")
        return False
    else:
        for character in subject_name:
            if character.isdigit() or character in reject_bucket:
                print("Numbers and special characters are NOT allowed")
                return False
            else:
                return True


