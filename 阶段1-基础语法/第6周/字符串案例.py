#邮箱格式验证:用户输入一个邮箱,验证邮箱格式是否正确(包含一个@和至少一个.)
#正确输出'邮箱格式正确',否则输出'邮箱格式错误'

#方式1
email = input('输入邮箱：')
if email.count('@') == 1 and email.count('.') >=1 :
    print(f'{email}邮箱格式合法')
else:
    print(f'{email}邮箱格式非法')

#方式2,使用in运算符
mail = input('输入邮箱:')
if mail.count('@') == 1 and '.' in mail:
    print(f'{mail}邮箱格式合法')
else:
    print(f'{mail}邮箱格式非法')
