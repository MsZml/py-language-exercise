# Ms.Z的python学习
# 时间:2023/2/1 21:23

with open('logo.png','rb') as src_file:
    with open('copylogo.png','wb') as target_file:
        target_file.write(src_file.read())



