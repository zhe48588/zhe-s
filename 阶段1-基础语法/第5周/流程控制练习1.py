#将1-1000之间(包含1000)所有5的倍数的数字累加起来
'''法1:
total = 0
for i in range(1,1001):
    if i%5==0:
        total+=i
print(total)
'''
#法2:
total = sum(range(5,1001,5))
print(total)
