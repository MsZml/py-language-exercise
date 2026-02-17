# Ms.Z的python学习
# 时间:2023/2/1 18:41

#with语句可以自动管理上下文资源，
# 无论什么原因跳出with块，
# 都能确保文件正确的关闭，
# 以此来达到释放资源的目的

#有with不用写close了，自己会离开关闭
with open('a.txt','r') as file:   #open('a.txt')就是上下文管理器
    print(file.read())

print(type(open('a.txt','r')))