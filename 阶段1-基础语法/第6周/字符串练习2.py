#输入10个字符串,反转后全部转换为大写,然后记录在列表中,最后遍历列表内容
list1 = []
for i in range(3):
    s = input('输入一个字符串:')
    s1 = s[::-1].upper()#反转每个字符串
    list1.append(s1)
    #若要整个列表内容顺序颠倒过来
    #list1.reverse()

print('反转大写后的列表为:',list1)
for i in list1:
    print(i)