# Ms.Z的python学习
# 时间:2023/2/1 21:34

import os
print(os.getcwd())

lst=os.listdir('../last')  #退到上级目录
print(lst)

#os.mkdir('newdir2') #创建一个文件夹
#os.makedirs('A/B/C')  #创建多级目录
#os.rmdir('newdir2')   #删除目录
#os.removedirs('A/B/C')  #删除多级目录
os.chdir('D:\\save data\\pycharm\\last')   #设置转移目录?这里不是很懂
print(os.getcwd())