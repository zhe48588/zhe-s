#num_list=[19,23,54,64,87,20,109,232,123,43,26,55,72]
#1.生成1-20的平方列表
#2.从如下数字列表中提取所有偶数,并计算其平方,组成一个新的列表
num_list=[19,23,54,64,87,20,109,232,123,43,26,55,72]
'''
num_list1 = []
for num in num_list:
    if num%2==0:
        num_list1.append(num)
print('偶数列表为:',num_list1)
num_list2 = [num**2 for num in num_list1]
print('平方列表为:',num_list2)
'''
#法2
num_list1 = [num**2 for num in num_list if num %2==0]
print('平方列表为:',num_list1)
'''
new_list = []
for i in range(1,21):
    new_list.append(i**2)
print('1-20平方列表为:',new_list)
'''
#法2:列表推导式,语法格式:[要插入的值 for i in 序列或列表]
new_list = [i**2 for i in range(1,21)]
print('1-20平方列表为:',new_list)

