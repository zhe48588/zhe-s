'''
startswith()检查字符串是否以指定子串开头,是则返回True.否则返回False
endswith()判断结尾
语法:字符串序列.startswith(子串,开始位置下标,结束位置下标)
如果设置了开始和结束位置，即在指定范围内检查
'''
str1='hello zhe and hello python'
print(str1.startswith('hello'))
print(str1.startswith('hell'))
print(str1.startswith('hels'))
print(str1.startswith('zhe'))

print(str1.endswith('python'))
print(str1.endswith('Python'))

'''
isalpha()如果字符串至少有一个字符并且所有字符都是字母则返回True,否则False
isdigit()如果字符串只包含数字则返回True否则返回False
isalnum()如果字符串至少有一个字符并且所有字符都是字母或数字则返回True,否则False
isspace()如果字符串只包含空白则返回True否则
'''