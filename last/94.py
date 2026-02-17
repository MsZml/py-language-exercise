# Ms.Z的python学习
# 时间:2023/2/1 22:15

#遍历当前目录，
import os
path=os.getcwd()
lst_files=os.walk(path)  #walk可以遍历当前目录下的所有子目录和文件
for dirpath,dirname,filename in lst_files:
    '''
print(dirpath)
    print(dirname)
    print(filename)
    print('------------')
    '''
    for dir in dirname:
        print(os.path.join(dirpath,dir))
        print('--------------------------===============================-')
    for file in filename:
        print(os.path.join(dirpath,file))

