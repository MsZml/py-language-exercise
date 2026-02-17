# Ms.Z的python学习
# 时间:2023/2/1 22:09
import os

#列出所有指定目录下的py文件
path=os.getcwd()
lst=os.listdir(path)
for filename in lst:
    if filename.endswith('.py'):
        print(filename)

