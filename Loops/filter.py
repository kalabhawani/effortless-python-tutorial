from functools import reduce

a = ["Geeks", "for", "Geeks"]

r = reduce(lambda result, current: result + " " + current, a)

print(r)




a = [2, 4, 6, 8]

r = reduce(lambda result, current: result + current, a)

print(r)