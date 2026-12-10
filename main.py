import random as rd

# Text Colors
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
PURPLE = "\033[35m"
CYAN = "\033[36m"
WHITE = "\033[37m"

# Styles
BOLD = "\033[1m"
UNDERLINE = "\033[4m"
RESET = "\033[0m"


# مصفوفة اللعبة
matrix = [
    [1 , 2 , 3],
    [4 , 5 , 6],
    [7 , 8 , 9]
]

# إختيارات اللعبة 
def game_option():
    print(CYAN)
    print("--------  LIST OPTIONS  ---------")
    print("1- Player vs Player")
    print("2- Bot vs Player")
    print("3- Player vs Bot")
    print("99- Exit")
    print("---------------------------------")

    option = int(input("Enter Your option : "))
    print(RESET)
    return option


# دالة بوت اللعبة
def bot(matrix , alama , alama_x):
    set_matrix = set()
    set_number = {1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9}
    set_zawiy = {1 , 3 , 7 , 9}
    set_wasat = {5,}
    
    
    for i in range(len(matrix)):
        set_matrix.update(matrix[i])
    
    # طبقة التفكير صفر
    bot_option_L0 = set_matrix & set_number
    
    set_watar1 = set([matrix[0][0] , matrix[1][1] , matrix[2][2]])
    set_watar2 = set([matrix[0][2] , matrix[1][1] , matrix[2][0]])
    
    for i in range(len(matrix)):
           
        set_row = set()
        set_colum = set()

       

        for j in range(len(matrix)):
            # فحص الأعمدة و السطور
            set_row.add(matrix[i][j])
            set_colum.add(matrix[j][i])

        
        
        # فحص فوز
        if len(set_row-set_number) == 1 and alama in (set_row) and len(set_row&set_number) == 1:
            filter_row = set_row & set_number
            filter_row = list(filter_row)
            print(f"{GREEN} CHECK {RESET}")
            return filter_row[0]

        if len(set_colum-set_number) == 1 and alama in (set_colum) and len(set_colum&set_number) == 1 :
            filter_colum = set_colum & set_number
            filter_colum = list(filter_colum)
            print(f"{GREEN} CHECK {RESET}")
            return filter_colum[0]
        
        if len(set_watar1-set_number) == 1 and alama in (set_watar1) and len(set_watar1&set_number) == 1 :
            filter_watar1 = set_watar1 & set_number
            filter_watar1 = list(filter_watar1)
            print(f"{GREEN} CHECK {RESET}")
            return filter_watar1[0]

        if len(set_watar2-set_number) == 1 and alama in (set_watar2) and len(set_watar2&set_number) == 1 :
            filter_watar2 = set_watar2 & set_number
            filter_watar2 = list(filter_watar2)
            print(f"{GREEN} CHECK {RESET}")
            return filter_watar2[0]

        

        
        # فحص الخسارة
        elif len(set_row-set_number) == 1 and alama_x in (set_row) and len(set_row&set_number) == 1:
            filter_row = set_row & set_number
            filter_row = list(filter_row)
            print(f"{RED} CHECK {RESET}")
            return filter_row[0]
                
        elif len(set_colum-set_number) == 1 and alama_x in (set_colum) and len(set_colum&set_number) == 1 :
            filter_colum = set_colum & set_number
            filter_colum = list(filter_colum)
            print(f"{RED} CHECK {RESET}")
            return filter_colum[0]

        elif len(set_watar1-set_number) == 1 and alama_x in (set_watar1) and len(set_watar1&set_number) == 1 :
            print(f"SET : {set_watar1} | Alama_x : {alama_x}")
            filter_watar1 = set_watar1 & set_number
            filter_watar1 = list(filter_watar1)
            print(f"{RED} CHECK {RESET}")
            return filter_watar1[0]

        elif len(set_watar2-set_number) == 1 and alama_x in (set_watar2) and len(set_watar2&set_number) == 1 :
            print(f"SET : {set_watar2} | Alama_x : {alama_x}")
            filter_watar2 = set_watar2 & set_number
            filter_watar2 = list(filter_watar2)
            print(f"{RED} CHECK {RESET}")
            return filter_watar2[0]        
    
    # حالة عادية
    else :
        print(f"{CYAN} CHECK {RESET}")
        # طبقة تفكير الأولى
        bot_option_L1 = set_zawiy & bot_option_L0
        bot_option_L1  = list(bot_option_L1)
            
        # طبقة تفكير الثانية
        bot_option_L2 = set_wasat & bot_option_L0
        bot_option_L2  = list(bot_option_L2)
        # شرط طبقة التفكير الأولى
        if bot_option_L1 :
            number = rd.randint(0 , len(bot_option_L1)-1)
            return bot_option_L1[number]
        # شرط طبقة التفكير الثانية
        elif bot_option_L2 :
            return bot_option_L2[0]

        elif not bot_option_L1 and not bot_option_L2 :
            filter_final = set_matrix&set_number
            filter_final = list(filter_final)
            print("CHECK")
            return filter_final[0]
            

# عرض اللعبة
def show_matrix(matrix) :
    for i in range(len(matrix)):
        print("-----------------")
        for j in range(len(matrix[i])):
            if matrix[i][j] == "X" :
                print( "|",RED + matrix[i][j]+ RESET , end=" | ")
            elif matrix[i][j] == "O" :
                print(  "|",YELLOW + matrix[i][j] + RESET, end=" | " )
            else :
               print( "|", matrix[i][j] , end=" | " ) 
        print()
        print("-----------------")

# الدالة مسؤولة عن تغيير الأدوار
def dor(count):
    if count%2!=0 :
        return "O"
    else :
        return "X"

# الدالة مسؤولة عن تحقق من إتباع القواعد

def check_rules(matrix , player):
    for i in range(len(matrix)):
        if player in matrix[i] :
            return True
        
    return False
        
    


# الدالة المسؤولة عن اللعب 
def game(matrix , count , player):
    count+=1
    while True :
        if not check_rules(matrix , player):
            player = int(input("Please , Enter The number scope [1 to 9] and found : "))
        else :
            break

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] == player :
                matrix[i][j] = dor(count)
                return count

# الدالة المسؤولة عن التحقق من الفوز 
def checkwin(matrix):
    set_matrix = set()
    set_number = {1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9}
    
    # الصفوف
    for i in range(len(matrix)):
        # صفوف
        if matrix[i][0] == matrix [i][1] == matrix[i][2] :
            A3lama = matrix[i][0]
            show_matrix(matrix)
            print(f"Player ({A3lama}) is winner")
            return 1
            
        # الأعمدة
        if matrix[0][i] == matrix [1][i] == matrix[2][i] :
            A3lama = matrix[0][i]
            show_matrix(matrix)
            print(f"Player ({A3lama}) is winner")
            return 1
    # الأوتار
    if matrix[0][0] == matrix[1][1] == matrix[2][2] :
        A3lama = matrix[1][1]
        show_matrix(matrix)
        print(f"Player ({A3lama}) is winner")
        return 1
    if matrix[0][2] == matrix[1][1] == matrix[2][0] :
        A3lama = matrix[1][1]
        show_matrix(matrix)
        print(f"Player ({A3lama}) is winner")
        return 1
    
    for i in range(len(matrix)):
        set_matrix.update(matrix[i])
        
    set_matrix&=set_number
    set_matrix = list(set_matrix)
    if not set_matrix :
        print("It is not found winner")
        return 0
    # اللعبة لاتزال جارية
    return 2
    # return [0 = حالة تعادل] , [1 = حالة وجود فائز] , [ 2 = حالة لعبة لم تنتهي]


# دالة التشغيل 
def main():
    count = 0
    option = game_option()
    match option :
        case 1 :
            while True :        
                show_matrix(matrix)
                player = int(input("Enter The number scope [1 to 9] and found : "))
                count = game(matrix , count , player)
                check = checkwin(matrix)

                if check == 1 or check == 0 :
                    return
                
        case 2 :
            while True :
                
                player_bot = bot(matrix , "O" , "X")
                count = game(matrix , count , player_bot)
                show_matrix(matrix)
                check = checkwin(matrix)
                if check == 1 or check == 0 :
                    return
                player = int(input("Enter The number scope [1 to 9] and found : "))
                count = game(matrix , count , player)
                check = checkwin(matrix)
                if check == 1 or check == 0 :
                    return
        case 3 :
            while True :
                show_matrix(matrix)
                player = int(input("Enter The number scope [1 to 9] and found : "))
                count = game(matrix , count , player)
                check = checkwin(matrix)
                if check == 1 or check == 0 :
                    return
                
                player_bot = bot(matrix , "X" , "O")
                count = game(matrix , count , player_bot)
                check = checkwin(matrix)
                if check == 1 or check == 0 :
                    return
                
        case 99 :
            print("Bye")
            return
    
            
main()