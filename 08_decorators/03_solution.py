import time

def cache(func):
    cache_items = {}
    def wrapper(*args, **kwargs):
        if args in cache_items:
            return cache_items[args]
        result = func(*args, **kwargs)
        cache_items[args] = result
        return result
    return wrapper


@cache
def long_function(a, b):
    time.sleep(4)
    return a+b

print(long_function(2,3))
print(long_function(2,3))
print(long_function(2,3))
print(long_function(3,2))
