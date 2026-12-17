while True:
    #第一步接收用户名和密码
    username = input('输入用户名:')
    password = input('输入密码:')
    

    #2.校验用户名和密码是否为空字符串
    if username=='' or password =='':
        print('不能为空,重新输入正确的用户名和密码')
        continue

    #3.判断用户名和密码是否正确
    match (username,password):#也可以用if,比较麻烦
        case ('zhe48588','123456'):
            print('正确,欢迎进入')
            break
        case ('xxx123456','666666'):
            print('正确,欢迎进入')
            break
        case _ :
            print('输入错误,重新输入正确的用户名和密码')

