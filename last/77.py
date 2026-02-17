# Ms.Z的python学习
# 时间:2023/1/30 20:30


#可以做定时发送的东西

import schedule
import time
def job():
    print('哈哈-----')

schedule.every(3).seconds.do(job)
while True:
    schedule.run_pending()
    time.sleep(1)              #time做一件事，每隔3秒休眠一秒








