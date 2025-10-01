import time


def decor(func):
    def wrapper():
        print('Before')
        func()
        print('AFTER')
    return wrapper


def time_run(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        res = func(*args, **kwargs)
        stop = time.perf_counter()
        duration = stop - start
        print(f'Функция {func.__name__} работает {duration: 2f} сек')
        return res
    return wrapper



@decor
def proba():
    print('PROBA')

@time_run
def etalon(n,m):
    print('START')
    time.sleep(n+m)
# if __name__ == '__main__':
#     # proba()
#     # fn = decor(proba)
#     # fn()
    etalon(3,1)

print('Hello world')


