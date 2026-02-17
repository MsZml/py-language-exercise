# Ms.Z的python学习
# 时间:2023/2/1 21:54

import os.path
print(os.path.abspath('92.py'))  #输出文件路径
print(os.path.exists('dem1.py'),os.path.exists('92.py'))  #判断文件是否存在
print(os.path.join('E:\\Python','demo13.py'))   #对路径进行拼接？啥意义？
print(os.path.split('D:\\save data\\pycharm\\last\\92.py'))  #把路径和文件名拆分
print(os.path.splitext('92.py'))  #拆分文件与后缀名
print(os.path.basename('D:\\save data\\pycharm\\last\\92.py'))  #提取文件
print(os.path.dirname('D:\\save data\\pycharm\\last\\92.py'))    #提取目录
print(os.path.isdir('D:\\save data\\pycharm\\last\\92.py'))  #判断是否是路径
