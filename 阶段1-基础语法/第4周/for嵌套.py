'''
for 元素 in 数据集1:
    循环体代码1
    .....2
    for 元素 in 数据集2:
        循环体代码1
        .....2
外层执行一次，内层执行n次(取决于数据集2中的个数)
'''
#打印长度为m,宽度为n的长方形
m = int(input('输入长为:'))
n = int(input('输入宽为:'))
for i in range(m):
    #每次输出以空字符串结束
    for j in range(n):
        print('*',end='')
    print()
#与while九九乘法表i j 联动同理



