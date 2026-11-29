def factorial(n):
    f = 1
    for i in range(2, n + 1):
        f *= i
    return f


def product(a, b):
    p = 1
    for i in range(a, b + 1):
        p *= i
    return p


print(product(1, 5))


def max_of_list(lst):
    m = lst[0]
    for d in lst:
        if d > m:
            m = d
    return m


print(max_of_list([11, 4, 72, 3, 10, 5, 5, 7, 80]))


def sum_and_avg(lst):
    total = 0
    for d in lst:
        total += d
    avg = total / len(lst)
    return total, avg


print(sum_and_avg([11, 4, 72, 3, 10, 5, 5, 7, 80]))


def pos_neg_even_odd(lst):
    pos = 0
    neg = 0
    even = 0
    odd = 0
    for d in lst:
        if d > 0:
            pos += 1
        elif d < 0:
            neg += 1
        if d % 2 == 0:
            even += 1
        else:
            odd += 1
    return pos, neg, even, odd


print(pos_neg_even_odd([11, -4, 72, 0, -10, 5]))


def factorial_list(lst):
    res = []
    for d in lst:
        res.append(factorial(d))
    return res


print(factorial_list([1, 2, 3, 4, 5]))

