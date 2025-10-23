"""
字符串开头或结尾匹配

你需要通过指定的文本模式去检查字符串的开头或者结尾，比如文件名后缀，URL Scheme等等
"""
from urllib.request import urlopen


def main():
    filename = 'spam.txt'
    print(filename.endswith('.txt'))

    print(filename.startswith('file:'))

    url = 'http://www.python.org'
    print(url.startswith('http:'))

    #匹配多种可能
    filenames = ['Makefile', 'foo.c', 'bar.py', 'spam.c', 'spam.h']
    res = [name for name in filenames if name.endswith(('.c', '.h'))]   #参数必须为元组
    print(res)

    #判断文件类型是否存在
    print(any(name.endswith('.py') for name in filenames))


def read_data(name):
    """
    匹配url成功读取响应信息，否则读取文件信息
    :param name:
    :return:
    """
    if name.startswith(('http:', 'https:', 'ftp:')):
        return urlopen(name).read()
    else:
        with open(name) as f:
            return f.read()

        """
        >>> choices = ['http:', 'ftp:']
        >>> url = 'http://www.python.org'
        >>> url.startswith(choices)
        Traceback (most recent call last):
        File "<stdin>", line 1, in <module>
        TypeError: startswith first arg must be str or a tuple of str, not list
        这个方法中必须要输入一个元组作为参数
        >>> url.startswith(tuple(choices))
        True
        """


if __name__ == '__main__':
    main()
    print(read_data('https://www.baidu.com/'))

