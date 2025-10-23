"""
使用多个界定符分割字符串
"""
import re


def main():
    line = 'asdf fjdk; afed, fjek,asdf, foo'
    res = re.split(r'[;,\s]\s*', line)
    print(res)

    #正则表达式中是否包含一个括号捕获分组,如果使用了捕获分组,那么被匹配的文本也将出现在结果列表中
    print(re.split(r'(;|,|\s)\s*', line))
    #非捕获分组
    print(re.split(r'(?:,|;|\s)\s*', line))

    fields = re.split(r'(;|,|\s)\s*', line)
    values = fields[0::2]   #2为步长
    delimiters = fields[1::2] + ['']    # 加[''] 防止丢失最后一个值
    print(values)
    print(delimiters)

    # >> >  # Reform the line using the same delimiters
    # 'asdf fjdk;afed,fjek,asdf,foo'
    print(''.join(v + d for v, d in zip(values, delimiters)))


if __name__ == '__main__':
    main()