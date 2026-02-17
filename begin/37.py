# Ms.Z的python学习
# 时间:2023/1/21 9:23

#劈分字符串
s='hello world Python'
lst=s.split()
print(lst)
s1='hello|world|Python'
print(s1.split(sep='|'))
print(s1.split(sep='|',maxsplit=1))

print('-------------')
#从右侧劈分字符串
print(s.rsplit()) #默认是空格
print(s1.rsplit('|'))
print(s1.rsplit(sep='|',maxsplit=1))

#判断合法标识符
s='hello,python'
print('1.',s.isidentifier())  #False
print('2.','hello'.isidentifier())  #True
print('3.','张三'.isidentifier())  #True
print('4','张三_123'.isidentifier())  #True

#判断指定的字符串是否全由空白字符组成（回车，换行，水平制表符）
print('5.','\t'.isspace())  #True

#判断指定的字符串是否全由字母组成
print('6.','abc'.isalpha())  #True
print('7','张三'.isalpha())  #True
print('8.','张三1'.isalpha())

#判断指定的字符串是否全由十进制的数字组成
print('9.','123'.isdecimal())
print('10.','123四'.isdecimal())
print('11.','IIIIII'.isdecimal())

#判断指定的字符串是否全由数字组成
print('12.','123'.isnumeric())
print('13.','123四'.isnumeric())
print('14.','II'.isnumeric())

#判断指定的字符串是否全由字母和数字组成
print('15.','abc1'.isalnum())
print('16','张三123'.isalnum())
print('17.','abc!'.isalnum())








