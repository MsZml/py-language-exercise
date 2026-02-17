# Ms.Z的python学习
# 时间:2023/1/31 10:13


src_file=open('logo.png','rb')
target_file=open('copylogo.png','wb')
target_file.write(src_file.read())

target_file.close()
src_file.close()
