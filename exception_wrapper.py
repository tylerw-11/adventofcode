import sys, traceback, inspect
from functools import wraps

# Gives concise information of exceptions
def log_exceptions(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            # Format function arguments
            args_list = [repr(a) for a in args]
            kwargs_list = [f"{k}={v!r}" for k, v in kwargs.items()]
            all_args = ", ".join(args_list + kwargs_list)

            # Extract error message
            tb = traceback.extract_tb(e.__traceback__)
            _, line_number, _, error_line = tb[-1]
            error_type = type(e).__name__
            
            # Format and output error message
            print(f"A {error_type} exception occurred on line {line_number} while calling {func.__name__}({all_args})")
            print("\t", error_line)
            print(e.__str__()[0].upper() + e.__str__()[1:])
            sys.exit()

    return wrapper

# Simplifies log_exceptions usage
def wrap_all_functions(module_name):
    module = sys.modules[module_name]
    for name, obj in inspect.getmembers(module):
        # Only wrap functions defined in THIS file (ignores imported functions)
        if inspect.isfunction(obj) and obj.__module__ == module_name:
            setattr(module, name, log_exceptions(obj))
