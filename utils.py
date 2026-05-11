import time

def strategy_timer(strategy):
    def wrap_func(*args, **kwargs):
        start = time.time()
        result = strategy(*args, **kwargs)
        end = time.time()
        print(f"strategy took {((end-start) * 1_000_000):2f}us")
        return result

    return wrap_func