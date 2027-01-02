# ===== 小测5:第5周内容复习(共100分,约40分钟)=====
# 规则:每题"# 你的答案"下面写代码
# 写完务必运行一遍!做完发我批改

# ---------- 第1题:心算 while True + break(10分)----------
# 题目:心算下面代码的输出,写在注释里
# i = 1
# while True:
#     if i == 4:
#         break
#     print(i, end=' ')
#     i += 1
# 提示:while True 是无限循环,只能靠 break 跳出;break 在 print 之前,所以 4 不会被打出来

# 你的答案:
# 输出:6

# ✅ 参考答案:
# 输出:1 2 3(一步一步模拟:i=1 打印 1 → i=2 打印 2 → i=3 打印 3 → i=4 时先 break,不会打印)


# ---------- 第2题:心算 for + continue(10分)----------
# 题目:心算下面代码的输出,写在注释里
# for i in range(1, 6):
#     if i % 2 == 0:
#         continue
#     print(i, end=' ')
# 提示:continue 跳过当前这一次;% 取余,i % 2 == 0 判断偶数

# 你的答案:
# 输出:1,3,5


# ---------- 第3题:登录操作(10分)----------
# 题目:用户名和密码都正确(admin / 123456)时输出"登录成功!"并退出循环;
# 错误时输出"用户名或密码错误,请重试!"并继续让用户输入
# 提示:① while True 让程序一直问 ② if 判断 + break 跳出循环
# 示例:输入 admin 和 123456 → 输出 登录成功!(程序结束)

# 你的答案:

while True:
    user = input('输入用户名:')
    password = input('输入密码:')
    if user=='admin' and password=='123456':
        print('登录成功')
        break
    else:
        print('用户名或密码错误,请重试!')


# ---------- 第4题:猜数游戏(10分)----------
# 题目:用 random 生成 1-100 的秘密数字,循环让用户猜:
# 猜对了 print('猜对了!') 并 break;
# 猜大了 print('猜大了');猜小了 print('猜小了')
# ⚠️ 提示:① randint 要放在循环外面,只生成一次!否则每猜一次秘密数字就变一次
# ② input 得到的是字符串,记得用 int() 转换再比较

# 你的答案:
import random
num = random.randint(1,100)
while True:
    gamer = int(input('输入1-100中的一个数:'))
    if gamer>num:
        print('猜大了')
    elif gamer<num:
        print('猜小了')
    else:
        print('猜对了')
        break


# ---------- 第5题:列表遍历 + in 判断(10分)----------
# 题目:num_list = [10, 20, 30, 40]
# ① 用 for 循环遍历,把每个元素打印出来(一行一个)
# ② 用 in 判断 30 是否在列表中,print 输出 True/False
# 示例:① 依次输出 10、20、30、40 ② 输出 True

# 你的答案:
num_list = [10, 20, 30, 40]
for i in num_list:
    print(i)
if 30 in num_list:
    print(True)

# ✅ 参考答案(② 更简洁:元素不在列表时也能正确输出 False):
print(30 in num_list)




# ---------- 第6题:列表合并 append(10分)----------
# 题目:list1 = [1, 2],list2 = [3, 4]
# 用 append 把 list2 的元素逐个添加到 list1,print 合并后的 list1
# 提示:for 遍历 list2,每次 append 一个元素(用解包 list1 + list2 也算对)
# 示例:输出 [1, 2, 3, 4]

# 你的答案:
list1 = [1, 2]
list2 = [3, 4]
list3 = [*list1, *list2]
print(list3)

# ---------- 第7题:列表去重(10分)----------
# 题目:num_list = [1, 2, 2, 3, 3, 3]
# 用 for + in 去重,把不重复的元素放进新列表 new_list,print 结果
# 提示:遍历时判断元素是否已经在 new_list 里,不在才 append
# 示例:输出 [1, 2, 3]

# 你的答案:
num_list = [1, 2, 2, 3, 3, 3]
new_list = []
for i in num_list:
    if i not in new_list:
        new_list.append(i)
print(new_list)

# ---------- 第8题:列表推导式(15分)----------
# 题目:① 用列表推导式生成 1-10 的平方列表,print 结果
# ② 从 num_list = [19, 23, 54, 64, 87, 20] 中提取所有偶数并计算其平方,
#    组成一个新列表,print 结果
# 提示:语法格式 [要插入的值 for i in 序列或列表];推导式后可以加 if 判断
# 示例:① 输出 [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
#      ② 输出 [2916, 4096, 400]

# 你的答案:
new_list1 = (i**2 for i in range(1,11))
print(new_list1)
num_list = [19, 23, 54, 64, 87, 20]
new_list2 = []
for i in num_list:
    if i%2==0:
        new_list2.append(i**2)
print(new_list2)

# ✅ 参考答案:
# ① 方括号 [] 才是列表推导式,圆括号 () 是生成器
new_list1 = [i**2 for i in range(1, 11)]
print(new_list1)
# ② 推导式 + if 判断,一行完成
num_list = [19, 23, 54, 64, 87, 20]
new_list2 = [i**2 for i in num_list if i % 2 == 0]
print(new_list2)
        

# ---------- 第9题:综合 —— while True 菜单(15分)----------
# 题目:循环显示菜单,让用户输入数字:
# 输入 1 → print('开始游戏');输入 2 → print('查看成绩');输入 3 → print('退出系统')并 break;
# 输入其他 → print('输入错误,请重新输入')
# 提示:① 可以用 if-elif-else,也可以用 match-case(复习第四周)
# ② 用 match-case 时,case _: 处理其他情况(_ 前面要有空格)
# 示例:输入 3 → 输出 退出系统(程序结束)

# 你的答案:
user = input('输入 1 → 开始游戏;输入 2 → 查看成绩;输入 3 → 退出系统:')
while True:
    match user:
        case '1':
            print('开始游戏')
        case '2':
            print('查看成绩')
        case '3':
            print('退出系统')
            break
        case _:
            print('其他情况')

# ✅ 参考答案:
while True:
    user = input('输入 1 → 开始游戏;输入 2 → 查看成绩;输入 3 → 退出系统:')  # ① input 必须在循环里,否则永远不重新问
    match user:
        case '1':  # ② case 后面匹配字符串必须带引号
            print('开始游戏')
        case '2':
            print('查看成绩')
        case '3':
            print('退出系统')
            break  # ④ 退出循环不能忘
        case _:
            print('输入错误,请重新输入')