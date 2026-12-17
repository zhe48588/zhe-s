'''
打印国际象棋棋盘，黑用#代替，白用@代替
# @ # @ # @ # @
@ # @ # @ # @ #
# @ # @ # @ # @
@ # @ # @ # @ #
# @ # @ # @ # @
@ # @ # @ # @ #
# @ # @ # @ # @
@ # @ # @ # @ #
'''
#1
for i in range(1,9):
    for j in range(i,8+i):#平移起点
        if j%2==1:
            print('#',end=' ')
        elif j%2==0:
            print('@',end=' ')
    print()
#2
'''
for i in range(8):         
    for j in range(8):
        if (i + j) % 2 == 0:   
            print('#', end=' ')
        else:
            print('@', end=' ')
    print()
'''