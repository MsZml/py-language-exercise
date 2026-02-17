# Ms.Z的python学习
# 时间:2023/1/20 17:06
#upper()把字符串中所有字符都转成大写字母
# lower()把字符串中所有字符都转成小写字母
# swapcase()把字符串中所有字符都转换成小写字母
# swapcase()把字符串中所有大写字母转成小写字母，把所有小写字母都转成大写字母
# capitalize()把第一个字符转换为大写，把其余字符转换为小写
# title()把每个单词中的第一个字符转换成大写，把每个单词的剩余字符转换为小写


s='hello,python'
a=s.upper()  #转换成大写之后，会产生一个新的字符串对象
print(a,id(a))
print(s,id(s))
print('--------------')
b=a.lower()
print(b,id(b))
b=s.lower()    #转换之后，会产生一个新的字符串对象
print(b,id(b))

s2='hello,Python'
print(s2.swapcase())
print(s2.title())


print('-------填充----------')
s='hello,Python'
print(s.center(20,'*')) #居中对齐
print(s.ljust(20,'*'))  #左对齐
print(s.ljust(10))
print(s.ljust(20))  #如果不写，则默认为空格

print('-----------------')
print(s.rjust(20,'*'))  #右对齐
print(s.rjust(20))
print(s.rjust(10))

print('==============')
#右对齐，使用0进行填充
print(s.zfill(20))
print(s.zfill(10))
print('-8910'.zfill(8))














