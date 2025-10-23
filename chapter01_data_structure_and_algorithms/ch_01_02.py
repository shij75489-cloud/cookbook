"""
解压可迭代对象赋值给多个变量
"""


def main():
    record = ('Dave', 'dave@example.com', '773-555-1212', '847-555-1212')
    name, email, *phone_numbers = record
    print(phone_numbers)

    *trailing, current = [10, 8, 7, 1, 9, 5, 10, 3]
    trailing_avg = sum(trailing) / len(trailing)
    print(current, trailing_avg)

    #星号表达式在迭代元素为可变长元组的序列时是很有用的
    records = [
        ('foo', 1, 2),
        ('bar', 'hello'),
        ('foo', 3, 4),
    ]

    def do_foo(x, y):
        print('foo', x, y)

    def do_bar(s):
        print('bar', s)

    for tag, *args in records:
        if tag == 'foo':
            do_foo(*args)
        elif tag == 'bar':
            do_bar(*args)

    #星号解压语法在字符串操作的时候也会很有用，比如字符串的分割
    line = 'nobody:*:-2:-2:Unprivileged User:/var/empty:/usr/bin/false'
    uname, *fields, homedir, sh = line.split(':')
    print(uname, fields, homedir, sh)

    #解压一些元素后丢弃它们
    record = ('ACME', 50, 123.45, (12, 18, 2012))
    name, *_, (*_, year) = record

if __name__ == '__main__':
    main()