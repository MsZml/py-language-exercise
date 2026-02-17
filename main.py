import curses
from curses import wrapper
from datetime import datetime

stdscr = curses.initscr()
count = 1


class StackBrowser(object):
    def __init__(self, length=200):
        self.item = []
        self.length = length

    def push(self, value):
        if self.is_full():
            return None
        else:
            self.item.append(value)

    def pop(self):
        if self.is_empty():
            return None
        self.item.pop()

    def top(self):
        if self.is_empty():
            return None
        return self.item[-1]

    def is_empty(self):
        return len(self.item) == 0

    def is_full(self):
        if len(self.item) >= self.length:
            return True

    def size(self):
        return len(self.item)

    def show_stack(self):
        print(self.item)


def print_board(stdscr):
    # stdscr.clear()
    # 清除屏幕
    for i in range(4):
        stdscr.addstr('-' * 22 + '\n')
        for j in range(4):
            stdscr.addstr('|')
            if board[i, j]:
                stdscr.addstr('{:^4d}'.format(board[i, j]))
            else:
                stdscr.addstr('    '.format())
        stdscr.addstr('|')
        stdscr.addstr('\n')
    stdscr.addstr('-' * 22 + '\n')


def print_browser(stdscr, order, stack, temp_stack):
    global count
    # datetime.now() 获取当前时间和日期
    # strftime 将日期格式化输出 年-月-日 时:分:秒
    now = '网页创建时间：{}'.format(datetime.now().strftime('%Y-%m-%d %H:%M:%S \n'))
    stdscr.clear()

    # 退出程序
    if order == ord('q'):
        exit()
    # 新建页面
    elif order == ord('n'):
        count += 1
        stack.push(now)
        while not temp_stack.is_empty():
            temp_stack.pop()
    # 后退功能
    elif order == ord('b'):
        length = stack.size()
        if length > 1:
            temp_stack.push(stack.top())
            stack.pop()
    # 前进功能
    elif order == ord('f'):
        length = temp_stack.size()
        if length >= 1:
            stack.push(temp_stack.top())
            temp_stack.pop()
    # 打印功能
    if stack.top():
        stack_size = stack.size()
        sum_size = stack.size() + temp_stack.size()
        stdscr.addstr(stack.top())
        stdscr.addstr('共创建了 {} 个页面 \n'.format(count))
        stdscr.addstr('当前页面：第 {} 页 \n'.format(stack_size))
        stdscr.addstr('共 {} 页 \n'.format(sum_size))


def main(stdscr):
    global count
    # 不显示输入
    curses.noecho()
    # 创建 stack 类
    # stack 为主栈
    # temp_stack 为副栈
    stack = StackBrowser()
    temp_stack = StackBrowser()
    # 获取当前时间
    now = '网页创建时间：{}'.format(datetime.now().strftime('%Y-%m-%d %H:%M:%S \n'))
    # 栈保存网页创建时间
    stack.push(now)
    stack_size = stack.size()
    sum_size = stack.size() + temp_stack.size()
    stdscr.addstr(stack.top())
    stdscr.addstr('共创建了 {} 个页面 \n'.format(count))
    stdscr.addstr('当前页面：第 {} 页 \n'.format(stack_size))
    stdscr.addstr('共 {} 页 \n'.format(sum_size))
    while 1:
        order = stdscr.getch()
        print_browser(stdscr=stdscr, order=order, stack=stack, temp_stack=temp_stack)


if __name__ == '__main__':
    wrapper(main)
