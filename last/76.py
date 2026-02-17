# Ms.Z的python学习
# 时间:2023/1/30 19:24

#sys与python解释器及其环境相关的标准库
import  sys
import time
import urllib.request
print(sys.getsizeof(24))  #获取对象所占据的内存大小
print(sys.getsizeof(45))
print(sys.getsizeof(True))
print(sys.getsizeof(False))

#time提供与时间相关的各种函数的标准库
print(time.time())
print(time.localtime(time.time()))
print(urllib.request.urlopen('http://www.baidu.com').read())



