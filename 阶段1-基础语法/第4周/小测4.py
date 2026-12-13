# ===== 小测4:阶段复习(第1-4周,共100分,约45分钟)=====
# 规则:每题"# 你的答案"下面写代码
# 写完务必运行一遍!做完发我批改

# ---------- 第1题:心算 range(10分)----------
# 题目:心算下面两段代码的输出,写在注释里
# ①
# for i in range(5):
#     print(i, end=' ')
# ②
# for i in range(2, 9, 3):
#     print(i)
# 提示:range 不写开始位置默认从 0 开始;结束位置不包含

# 你的答案:
# ① 输出:0 1 2 3 4
# ② 输出:2,5,8


# ---------- 第2题:for + range 累加(10分)----------
# 题目:用 for 循环计算 1 到 50 之间所有偶数的和,print 输出结果
# 提示:range(开始, 结束, 步长),注意结束位置不包含;步长 2 可以只取偶数
# 示例:输出 650

# 你的答案:
total = 0
for i in range(1,51):
    if i%2==0:
        total+=i
print(total)

# ---------- 第3题:match-case 判断星期(10分)----------
# 题目:输入数字 1-7,用 match-case 输出:
# 1 → 星期一,2 → 星期二,...,5 → 星期五
# 6 或 7 → 周末
# 其他 → 输入错误
# 提示:① input 得到的是字符串,case 后面 '1' 要带引号
# ② 用 | 合并 6 和 7 两个模式 ③ 用 _ 处理其他情况(_ 前面要有空格)
# 示例:输入 6 → 输出 周末

# 你的答案:
num = int(input('输入数字1-7:'))
match num :
    case 1:
        print('星期一')
    case 2:
        print('星期二')
    case 3:
        print('星期三')
    case 4:
        print('星期四')
    case 5:
        print('星期五')
    case 6|7:
        print('周末')
    case _:
        print('其他')

# ---------- 第4题:字符串判断(10分)----------
# 题目:输入一个字符串 s,依次 print 输出(True/False):
# ① 是否以 'py' 开头(startswith)
# ② 是否以 'on' 结尾(endswith)
# ③ 是否全部是字母(isalpha)
# ④ 是否全部是数字(isdigit)
# 示例:输入 python → True True True False

# 你的答案:
s = 'python'
print(s.startswith('py'))
print(s.endswith('on'))
print(s.isalpha())
print(s.isdigit())


# ---------- 第5题:字符串大小写与去空格(10分)----------
# 题目:s = 'hello world',s2 = '  hi  ',依次 print 输出:
# ① s 全大写(upper)
# ② s 每个单词首字母大写(title)
# ③ s 第一个字符大写(capitalize)
# ④ s2 去掉两侧空格(strip)
# 示例:依次输出 HELLO WORLD、Hello World、Hello world、hi

# 你的答案:
s = 'hello world'
s2 = '  hi  '
print(s.upper())
print(s.title())
print(s.capitalize())
print(s2.strip())


# ---------- 第6题:replace / split / join(10分)----------
# 题目:s = 'apple and banana and orange'
# ① 用 replace 把 'and' 全部替换成 '&',print 结果
# ② 用 split 按 'and' 分割,print 结果
# ③ 用 join 把 ['a','b','c'] 用 '-' 连接成字符串,print 结果
# 提示:split 返回的是列表,直接 print 没问题
# 示例:③ 输出 a-b-c

# 你的答案:
s = 'apple and banana and orange'
print(s.replace('and','&'))
print(s.split('and'))
s1=['a','b','c']
print('-'.join(s1))


# ---------- 第7题:for 嵌套打印三角形(15分)----------
# 题目:用 for 嵌套循环打印下面的图形(5 行):
# *
# **
# ***
# ****
# *****
# 提示:① 外层 for i in range(1, 6) 控制行数
# ② 内层 for j in range(i) 控制每行星号个数
# ③ print('*', end='') 不换行,内层结束后空 print() 换行

# 你的答案:
for i in range(1,6):
    for j in range(1,i+1):
        print('*',end='')
    print()


# ---------- 第8题:for 版 99 乘法表(15分)----------
# 题目:用 for 嵌套循环打印 99 乘法表(1 到 9)
# 提示:① 外层 for i in range(1, 10) 控制行
# ② 内层 for j in range(1, ?),想想第 i 行有几列,range 的结束位置要不要 +1
# ③ print(f'{j}*{i}={i*j}', end='\t') ④ 内层结束后空 print() 换行
# 示例(前 2 行):
# 1*1=1
# 2*1=2	2*2=4

# 你的答案:
for i in range(1,10):
    for j in range(1,i+1):
        print(f'{i}*{j}={i*j}', end='\t')
    print()

# ---------- 第9题:前三周综合回顾(10分)----------
# 题目:心算下面输出,写在注释里
# ① print(17 // 5)  print(17 % 5)  print(2 ** 4)
# ② s = 'hello world',print(s[::-1])
# ③
# i = 0
# while i < 5:
#     if i == 3:
#         break
#     print(i, end=' ')
#     i += 1
# 提示:// 整除、% 取余、** 指数;[::-1] 倒序;break 终止循环

# 你的答案:
# ① 输出:3
# ② 输出:2
# ③ 输出:16
