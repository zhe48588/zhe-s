long = int(input('输入直角边边长:'))
for i in range(1,long+1):
    for j in range(1,i+1):
        print('*',end='')
    print()
#range起始位置从1开始，若从0开始，内部第一次循环变为range(0,0)，第一行打印空白