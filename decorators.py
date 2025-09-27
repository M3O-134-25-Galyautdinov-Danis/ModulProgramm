import time
from functools import wraps

def log_start_stop(func):
    def wrapper(*args, **kwargs):
        print("Run function")
        result = func(*args, **kwargs)
        print("Stop function")
        return result
    return wrapper

def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Execution time: {end - start:.6f} sec")
        return result
    return wrapper

def log_args_result(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Arguments: {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"Result: {result}")
        return result
    return wrapper
