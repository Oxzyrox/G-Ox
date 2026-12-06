# مصفوفة اللعبة
matrix = [
    [1 , 2 , 3],
    [4 , 5 , 6],
    [7 , 8 , 9]
]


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
def game(matrix , count):
    count+=1
    player = int(input("Enter The number scope [1 to 9] and found:"))
    
   
    if check_rules(matrix , player) :
        pass
    else :
        count-=1
        print("The number is not found")
        return game(matrix , count) 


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
    while True :
        show_matrix(matrix)
        count = game(matrix , count)
        if checkwin(matrix) :
            return
            
main()