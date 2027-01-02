#元组定义完成后不可修改,只能查询
#元组 = (元素1,元素2,...)
#tuple()
#count()统计某元素出现次数
#index()查找某元素索引位置
t1 = (80,95,78,50,76,80,85,20)
print(type(t1))
print(t1[0])
print(t1[-1])
#切片
print(t1[0:5:1])
print(t1.count(80))
print(t1.index(78))