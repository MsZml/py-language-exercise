# Ms.Z的python学习
# 时间:2023/2/1 17:43

#flush和close不能换，否则报错，flush后面还能写

file=open('d.txt','a')
file.write('hello')
file.flush()
file.write('world')
file.close()
