import time

def time_function(func, args, n_trials=10) -> float:
    """
    Args:
        func: A function that takes args as its argument
        args: The argument to pass into func
        n_trials: The number of trials to do before returning the fastest time to run

    Returns:
        How long func takes to run with argument args. Returns -1 when the number of
        trials is infinity or negative
    """
    if n_trials == float('inf') or n_trials < 0:
        return -1

    best_result = float('inf')

    for _ in range(n_trials):
        start = time.time()

        func(args)

        end = time.time()

        if (end - start) < best_result:
            best_result = end - start

    return best_result

    
def time_function_flexible(func, args, n_trials=10) -> float:
    """
    Args:
        func: A function that takes args as its arguments
        args: The arguments to pass into func as a tuple
        n_trials: The number of trials to do before returning the fastest time to run

    Returns:
        How long func takes to run with arguments args. Returns -1 when the number of
        trials is infinity or negative
    """
    if n_trials == float('inf') or n_trials < 0:
        return -1

    best_result = float('inf')

    for _ in range(n_trials):
        start = time.time()

        func(*args)

        end = time.time()

        if (end - start) < best_result:
            best_result = end - start

    return best_result


if __name__ == '__main__':
    # Some tests to see if time_function works
    def test_func(L):
        for item in L:
            item *= 2

    L1 = [i for i in range(10**5)]
    t1 = time_function(test_func, L1)

    L2 = [i for i in range(10**6)] # should be 10x slower to operate on every item
    t2 = time_function(test_func, L2)

    print("t(L1) = {:.3g} ms".format(t1*1000))
    print("t(L2) = {:.3g} ms".format(t2*1000))
