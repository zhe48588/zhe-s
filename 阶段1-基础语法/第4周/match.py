#模式匹配match...case
day = int(input('输入星期1-7:'))
match day:
    case 1:
        print('星期一')
    case '2':
        print('2')
    case '3':
        print('3')
    case '4':
        print('4')
    case '5':
        print('5')
    case '6'|'7':#|表示或，匹配多个模式中的一个
        print('周末')
    case _:#_表示匹配其他情况,_前面要有个空格，作用相当于else
        print('错误')
#模式匹配，准确匹配数据的结构和内容,匹配成功则执行操作
#可以用match...case代替条件比较多的if...elif语句