import random
from time import time

def inside(wgwg):
    x = random.random()
    y = random.random()
    return x*x + y*y < 1


def calc_pi(num_samples=100000):
    count = 0
    for i in range(0, num_samples):
        if inside(0):
            count = count + 1
    pi = (4.0 * count) / num_samples
    return pi

def calc_pi_paral(num_samples=100000):
    count = sc.parallelize(range(0, num_samples)).filter(inside).count()
    pi = (4.0 * count) / num_samples
    return pi

def time_func(func, n):
    t0 = time()
    print(f'Running {func.__name__} with n={n}')
    res = func(n)
    print(f'Result={res}')
    t1 = time()
    elapsed = round(t1 - t0, 8)
    print(f'Done in {elapsed} sec')

#print(inside(325))


#time_func(calc_pi, 1_000)
#time_func(calc_pi_paral, 20_000_000)

#sc.stop()
#sc = SparkContext('spark://go2:7077')
#time_func(calc_pi_paral, 500_000_000)

print(inside(0))