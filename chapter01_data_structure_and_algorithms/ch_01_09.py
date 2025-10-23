"""
查找两字典的相同点
"""

def main():
    a = {
        'x': 1,
        'y': 2,
        'z': 3
    }

    b = {
        'w': 10,
        'x': 11,
        'y': 2
    }

    # Find keys in common
    print(a.keys() & b.keys()) # { 'x', 'y' }

    # Find keys in a that are not in b
    print(a.keys() - b.keys())  # { 'z' }

    print(b.keys() - a.keys())  # { 'w' }

    # Find (key,value) pairs in common
    print(a.items() & b.items())  # { ('y', 2) }

    # values()方法也是类似，但是它并不支持这里介绍的集合操作,某种程度上是因为值视图不能保证所有的值互不相同,建能保证互不相同

if __name__ == '__main__':
    main()
