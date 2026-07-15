# Timing decorator
def timer2(delay):
    def timer(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # start = time.asctime()
            start = time.time()
            print("Started: ", start)
            time.sleep(delay)
            print(f"Sum : {func(*args, **kwargs)}")
            # end = time.asctime().split()
            end = time.time()
            print(f"End : {end}")
            print("Time taken: ",end-start)
        return wrapper
    return timer

@timer2(0)
def add(x,y):
    """ This is a Doc String"""
    su = 0
    for i in range(1, x + y + 1):
        su += i
    return su

add(100000,200000)
print(add.__doc__)
print(time.asctime())
print(list(time.asctime().split()))