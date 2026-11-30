gamer = input('玩家操作:')
match gamer :
    case '上'|'w'|'W' :
        print('向上移动')
    case '下'|'s'|'S' :
        print('向下移动')
    case '右'|'d'|'D':
        print('向右移动')
    case '左'|'a'|'A' :
        print('向左移动')
    case '攻击'|'j'|'J' :
        print('玩家攻击')
    case '跳'|' ' :
        print('玩家跳跃')
    case '退出'|'esc'|'ESC' :
        print('退出游戏')