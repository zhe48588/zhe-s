#将用户输入的10个数字存储到一个列表中，并将列表中的数字进行排序，输出其中的最小值最大值和平均值
num_list = []
for i in range(10):
    num=int(input('输入一个有效的数字:'))
    num_list.append(num)
print('数字列表为:',num_list)
#排序
num_list.sort()
print('排序后的数字列表:',num_list)
max_num = num_list(-1)
print('最大值:',max_num)
min_num = num_list(0)
print('最小值:',min_num)
average_num = sum(num_list)/len(num_list) #sun函数直接求和 len语句获取长度(元素个数14)
print('平均值:',average_num)