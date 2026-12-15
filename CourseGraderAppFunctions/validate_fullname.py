#08122026

def validate_fullname(name):
    reject_bucket=["0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
                ".", ",", "?", "!", ":", ";", "'", "_", "…",       
                "(", ")", "[", "]", "{", "}", "<", ">",           
                "/", "|", "~", "`", "@", "#", "$", "%", "^", "&", "*", "+", "=",       
                "¢", "£", "¥", "€", "₧", "±", "×", "÷", "π", "Σ", "α", "°", "µ",             
                "©", "®", "™", "§", "¶", "•", "–", "—", "†", "‡", "‰", "¡", "¿",       
                 "←", "↑", "→", "↓", "↔", "♥", "♦", "♣", "♠", "♪", "♫", '"', "\\"]
    if name=="":
        print("You can't submit an empty field")
        return False
    elif name[-1]==" " or name[0]==" ":
        print("Invalid name: Too many spaces!")
        return False
    elif name.isdigit():
        print("Names cannot be numbers. \n INVALID INPUT ")
        return False
    elif " " not in name:
        print("First name or last name is missing")
        return False
    else:
        for character in name:
            if character.isdigit() or character in reject_bucket:
                print("Numbers and special characters are NOT allowed")
                return False
            else:
                return True


