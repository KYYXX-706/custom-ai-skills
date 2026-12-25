# Independent synthetic exercise: y=(x-2)^2+1 on [0,3].
def f(x):
    return (x - 2) ** 2 + 1

candidates = [(x, f(x)) for x in (0, 2, 3)]
assert min(v for _, v in candidates) == 1
assert max(v for _, v in candidates) == 5
assert all(1 <= f(i / 100) <= 5 for i in range(301))
print('verified: minimum 1, maximum 5')
