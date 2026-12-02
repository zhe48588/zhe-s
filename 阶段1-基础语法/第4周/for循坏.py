'''range语句:
range(end):获取一个从0开始到end的结束的数字序列(不包含end)
range(start,end):获取一个从start开始到end结束的数字序列(不包含end)
range(start,end,step):获取一个从start开始到end结束的数字序列,step步长(不包含end)
'''
#求1-100奇数的和
total = 0
for i in range(1,101,2):
    print(i)
    total+=i
print(total)
    
