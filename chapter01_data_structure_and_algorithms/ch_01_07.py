"""
字典排序
"""

from collections import OrderedDict


def main():
    d = OrderedDict()
    d['foo'] = 1
    d['barr'] = 5
    d['spam'] = 3
    d['grok'] = 4
    # Outputs "foo 1", "bar 2", "spam 3", "grok 4"
    for key in d:
        print(key, d[key])


if __name__ == '__main__':
    main()