import random
num = random.randint(1,100)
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

