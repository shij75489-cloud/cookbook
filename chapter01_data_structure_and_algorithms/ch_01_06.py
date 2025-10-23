"""
字典中的键映射多个键值
"""
from collections import defaultdict


def main():
    #方法一
    d = {
        'a': [1, 2, 3],
        'b': [4, 5]
    }
    e = {
        'a': {1, 2, 3},
        'b': {4, 5}
    }

    #方法二
    #保持元素的插入顺序使用列表
    d = defaultdict(list)
    d['a'].append(1)
    d['a'].append(2)
    d['b'].append(4)
    d['b'].append(4)
    print(d)

    #去掉重复元素使用集合
    d = defaultdict(set)
    d['a'].add(1)
    d['a'].add(2)
    d['b'].add(4)
    d['b'].add(4)
    print(d)

    #方法三
    d = {}  # 一个普通的字典
    d.setdefault('a', []).append(1)
    d.setdefault('a', []).append(2)
    d.setdefault('b', []).append(4)

    pairs = [
        ('a', 1),
        ('b', 2),
        ('a', 3),
        ('c', 4),
        ('b', 5),
        ('a', 6)
    ]
    d = defaultdict(list)
    for key, value in pairs:
        d[key].append(value)
    print(d)

if __name__ == '__main__':
    main()