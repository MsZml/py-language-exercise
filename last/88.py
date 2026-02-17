# Ms.Z的python学习
# 时间:2023/2/1 18:43

'''
MyContentMgr实现了特殊方法__enter__(),__exit__()称为该类对象遵守了上下文管理器协议
该类对象的实例对象，称为上下文管理器
'''

class MyContentMgr(object):
    def __enter__(self):
        print('enter方法被调用执行了')
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):    #离开运行时上下文，自动调用上下文管理器的特殊方法__exit__()
        print('exit方法被调用了')

    def show(self):
        print('show方法被调用执行了')


with MyContentMgr() as file:  #相当于file=MyContentMgr()
    file.show()