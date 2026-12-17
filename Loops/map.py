s = ['1', '2', '3', '4']
res = map(int, s)
print(list(res))


def double(val):
    return val * 2

a = [1, 2, 3, 4]    
res = list(map(double, a))
print(res)


a = [1, 2, 3, 4]
res = list(map(lambda x: x ** 2, a))
print(res)


a = [1, 2, 3]
b = [4, 5, 6]
res = map(lambda x, y: x + y, a, b)
print(list(res))


nums = (1, 2, 3)
res = tuple(map(lambda x: x + 1, nums))
print(res)


fruits = ['apple', 'banana', 'cherry']
res = map(str.upper, fruits)
print(list(res))


words = ['apple', 'banana', 'cherry']
res = map(lambda s: s[0], words)
print(list(res))



s = ['  hello  ', '  world ', ' python  ']
res = map(str.strip, s)
print(list(res))