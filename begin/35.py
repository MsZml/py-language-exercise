# Ms.Z的python学习
# 时间:2023/1/18 18:59

#字符串驻留机制
'''
1：字符串长度为0或1时

2：符合标识符的字符串

3：字符串只在编译时进行驻留，而非运行时

4：[-5，256]之间的整数数字
'''

#字符串的查询操作
s='hello,hello'
print(s.index('lo'))  #3  顺序索引，0123...
print(s.find('lo'))  #3   顺序索引，0123...
print(s.rindex('lo'))  #9  逆向索引，-1，-2，-3
print(s.rindex('lo'))  #9  逆向索引，-1，-2，-3

print(s.find('k'))  #-1
#print(s.index('k'))  #ValueError: substring not found

print('---------------')
print(s.rfind('k'))
#print(s.rindex('k'))  #ValueError: substring not found

#建议使用find,rfind







