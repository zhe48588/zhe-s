#简易计算器,输入两个数字和运算符号(+-*/),输出结果
num1 =  float(input('输入第一个数:'))
num2 =  float(input('输入第二个数:'))
yunsuanfu = input('输入运算符号(+-*/)')
match yunsuanfu :
    case "+" :
        print(num1+num2)
    case "-" :
        print(num1-num2)
    case "*" :
        print(num1*num2)
    case "/" if num2 !=0: #可以在case条件后直接加if语句进行判断
        print(num1/num2)
    case _:
        print('错误')



    