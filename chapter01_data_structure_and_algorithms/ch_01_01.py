"""
将序列分解为单独的变量
    任何的序列（或者是可迭代对象）可以通过一个简单的赋值操作来分解为单独的变量。 唯一的要求就是变量的总数和结构必须与序列相吻合
"""


def main():
    #例一
    data = ['ACME', 50, 91.1, (2012, 12, 21)]
    name, shares, price, date = data

    name, shares, price, (year, mon, day) = data

    print(name, shares, price, date,year,mon,day)

    #例二
    s = 'Hello'
    a, b, c, d, e = s
    print(a, b, c, d, e)

    #例三
    data = ['ACME', 50, 91.1, (2012, 12, 21)]
    _, shares, price, _ = data
    print(shares, price)


if __name__ == '__main__':
    main()
