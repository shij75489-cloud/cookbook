"""
保留最后 N 个元素
"""
from collections import deque


def search(lines, pattern, history=5):
    previous_lines = deque(maxlen=history)  #不设置最大队列大小，那么就会得到一个无限大小队列
    for line in lines:
        if pattern in line:
            yield line, previous_lines  #将搜索过程代码和使用搜索结果代码解耦
        previous_lines.append(line)

# Example use on a file
if __name__ == '__main__':
    with open(r'../../cookbook/somefile.txt') as f:
        for line, prevlines in search(f, 'python', 5):
            for pline in prevlines:
                print(pline, end='')
            print(line, end='')
            print('-' * 20)