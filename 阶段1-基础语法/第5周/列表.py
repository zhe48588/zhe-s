#列表名称 = [元素1,元素2,元素3...]
#列表可以存储不同类型的元素，可以重复可以修改，有序
s = [56,90,88,65,90,'A','Hello',True]

#访问列表元素
#获取
print(s[0])
print(s[-8])

#修改
s[5] = 'ABC'
print(s)

#删除
del s[6]
print(s)

#指定的索引超出范围会报错
#遍历
for item in s:
    print(item)