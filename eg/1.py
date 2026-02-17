# Ms.Z的python学习
# 时间:2023/2/4 17:19


#使用print方式进行输出（输出的目的地是文件）
fp=open('D:\savedata\pycharm\eg/text.txt','w')
print('奋斗成就更好的你',file=fp)
fp.close()

#第二种方式，使用文件读写操作
with open('D:\savedata\pycharm\eg/text1.txt','w') as file:
    file.write('奋斗成就更好的你')