import numpy as np
from decorators import log_start_stop, measure_time, log_args_result

@log_start_stop
@measure_time
@log_args_result
def square(x):
    return x**2

@log_start_stop
def cube(x):
    return x**3

@measure_time
def sine(x):
    return np.sin(x)

@measure_time
def cosine(x):
    return np.cos(x)

@log_args_result
def exp_func(x):
    return np.exp(x)

# Словарь для выбора функций
functions = {
    1: ("x^2", square),
    2: ("x^3", cube),
    3: ("sin(x)", sine),
    4: ("cos(x)", cosine),
    5: ("exp(x)", exp_func),
}
