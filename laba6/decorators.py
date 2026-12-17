import functools

def logging_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
         print("Йде обчислення...")
         return func(*args, **kwargs)
    return wrapper