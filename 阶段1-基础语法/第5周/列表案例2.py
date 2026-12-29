#合并两个列表，并对合并后的结果进行去重处理(去除重复元素)
#num_list1=[19,23,54,64,875,20,109,232,123,54]
#num_list2=[55,80,72,35,60,123,54,29,91]
num_list1=[19,23,54,64,875,20,109,232,123,54]
num_list2=[55,80,72,35,60,123,54,29,91]
#合并
for num in num_list2:
    num_list1.append(num)
print('合并后的列表为:',num_list1)

#去重
new_list = []
for num in num_list1:
    #判断new_list中是否有num元素，若不存在(not in)则添加
    if num not in new_list:#判断元素是否在列表(in运算符的使用)
        new_list.append(num)
print('去重后的列表为:',new_list)