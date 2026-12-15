#打印数字金字塔
h = int(input('输入需要多少行:'))
for i in range(1,h+1):
    for j in range(1,i+1):
        print(j,end='')
    print()