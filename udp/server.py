# Ms.Z的python学习
# 时间:2023/4/17 15:09

import socket
s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
host='127.0.0.1'
port = 8888
try:
    while True:
        send_data = input('我：\n   ')
        s.sendto(send_data.encode(),(host,port))
        receive_data,addr = s.recvfrom(1024)
        print(str(addr)+':')
        print(receive_data.decode('utf-8'))
except KeyboardInterrupt:
    s.close()
    quit()
