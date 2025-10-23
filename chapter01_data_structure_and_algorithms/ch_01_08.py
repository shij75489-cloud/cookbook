"""
字典的运算
"""

def main():
    prices = {
        'ACME': 45.23,
        'AAPL': 612.78,
        'IBM': 205.55,
        'HPQ': 37.20,
        'FB': 10.75
    }

    # zip() 函数创建的是一个只能访问一次的迭代器
    min_price = min(zip(prices.values(), prices.keys()))
    print(min_price)
    max_price = max(zip(prices.values(), prices.keys()))
    print(max_price)

    prices_sorted = sorted(zip(prices.values(), prices.keys()))
    print(prices_sorted)

    # 对键运算
    min(prices)  # Returns 'AAPL'
    max(prices)  # Returns 'IBM'
    # 对值运算
    min(prices.values())  # Returns 10.75
    max(prices.values())  # Returns 612.78

    print(min(prices, key=lambda k: prices[k]))  # Returns 'FB'
    print(max(prices, key=lambda k: prices[k]))  # Returns 'AAPL'

    # 最小或最大值有重复的，那么拥有最小或最大键的实体会返回
    # >>> prices = { 'AAA' : 45.23, 'ZZZ': 45.23 }
    # >>> min(zip(prices.values(), prices.keys()))
    # (45.23, 'AAA')
    # >>> max(zip(prices.values(), prices.keys()))
    # (45.23, 'ZZZ')

if __name__ == '__main__':
    main()