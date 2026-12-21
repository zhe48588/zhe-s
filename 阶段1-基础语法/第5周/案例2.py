import random
num = random.randint(1,100)#必须在循环外面，否则每次循环都会生成一个新的随机数
while True:
    player = input('输入一个整数:')
    if not player.isdigit():
        print('请输入数字!')
        continue
    player = int(player)
    
    if player>num:
        print('猜大了')
    
    elif player<num:
        print('猜小了')
    
    else :
        print('游戏结束，系统退出')
        break

print(f'生成的随机数为{num}')