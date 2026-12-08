import random as rd

# مصفوفة اللعبة
matrix = [
    [1 , 2 , 3],
    [4 , 5 , 6],
    [7 , 8 , 9]
]

# إختيارات اللعبة 
def game_option():
    print("--------  LIST OPTIONS  ---------")
    print("1- Player vs Player")
    print("2- Player vs Bot")
    print("99- Exit")
    print("---------------------------------")

    option = int(input("Enter Your option :"))
    return option


# دالة بوت اللعبة
def bot(matrix):
    set_matrix = set()
    set_number = {1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9}
    set_zawiy = {1 , 3 , 7 , 9}
    set_wasat = {5,}
    
    
    for i in range(len(matrix)):
        set_matrix.update(matrix[i])
    
    # طبقة التفكير صفر
    bot_option_L0 = set_matrix & set_number
    
    for i in range(len(matrix)):
           
        set_row = set()
        set_colum = set()
        
        for j in range(len(matrix)):
            set_row.add(matrix[i][j])
            set_colum.add(matrix[j][i])        

        # فحص فوز
        if len(set_row-set_number) == 1 and "O" in (set_row):
            if len(set_row&set_number) == 1 :
                filter_row = set_row & set_number
                filter_row = list(filter_row)
                return filter_row[0]
            else :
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
                
        

        if len(set_colum-set_number) == 1 and "O" in (set_colum):
            if len(set_colum&set_number) == 1 :
                filter_colum = set_colum & set_number
                filter_colum = list(filter_colum)
                return filter_colum[0]
            else :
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
            
            
        
        
        # 
        # فحص الخسارة
        elif len(set_row-set_number) == 1 and "X" in (set_row):
            if len(set_row&set_number) == 1 :
                filter_row = set_row & set_number
                filter_row = list(filter_row)
                return filter_row[0]
                
        elif len(set_colum-set_number) == 1 and "X" in (set_colum):
            if len(set_colum&set_number) == 1 :
                filter_colum = set_colum & set_number
                filter_colum = list(filter_colum)
                return filter_colum[0]
        # حالة عادية
        else :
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
    
    



# عرض اللعبة
def show_matrix(matrix) :
    for i in range(len(matrix)):
        print("-----------------")
        for j in range(len(matrix[i])):
            print( "|", matrix[i][j] , end=" | ")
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


# الدالة المسؤولة عن اللعب 
def game(matrix , count , player):
    count+=1
    
    if not check_rules(matrix , player) :
        count-=1
        print("The number is not found")
        return game(matrix , count , player)
         
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] == player :
                matrix[i][j] = dor(count)
                return count

# الدالة المسؤولة عن التحقق من الفوز 
def checkwin(matrix):
    # الصفوف
    for i in range(len(matrix)):
        # صفوف
        if matrix[i][0] == matrix [i][1] == matrix[i][2] :
            A3lama = matrix[i][0]
            show_matrix(matrix)
            print(f"Player ({A3lama}) is winner")
            return True
            
        # الأعمدة
        if matrix[0][i] == matrix [1][i] == matrix[2][i] :
            A3lama = matrix[0][i]
            show_matrix(matrix)
            print(f"Player ({A3lama}) is winner")
            return True
    # الأوتار
    if matrix[0][0] == matrix[1][1] == matrix[2][2] :
        A3lama = matrix[1][1]
        show_matrix(matrix)
        print(f"Player ({A3lama}) is winner")
        return True
    if matrix[0][2] == matrix[1][1] == matrix[2][0] :
        A3lama = matrix[1][1]
        show_matrix(matrix)
        print(f"Player ({A3lama}) is winner")
        return True
    


# دالة التشغيل 
def main():
    count = 0
    option = game_option()
    match option :
        case 1 :
            while True :        
                show_matrix(matrix)
                player = int(input("Enter The number scope [1 to 9] and found:"))
                count = game(matrix , count , player)
                if checkwin(matrix) :
                    return
        case 2 :
            while True :
                
                player_bot = bot(matrix)
                count = game(matrix , count , player_bot)
                show_matrix(matrix)
                if checkwin(matrix) :
                    return
                player = int(input("Enter The number scope [1 to 9] and found:"))
                count = game(matrix , count , player)
                if checkwin(matrix) :
                    return

                
        case 99 :
            print("Bye")
            return
    
            
main()
