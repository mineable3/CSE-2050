
def trib(k: int) -> int:
    """Calculates the k item in the tribonacci series"""
    return _trib(k, {1:0, 2:0, 3:1})

def _trib(k: int, solved: dict) -> int:
    """
    Calculates the k item in the tribonacci series

    Args:
        k (int): The item to return from the series
        solved (dict): A dictionary of already solved solutions
    """
    if k in solved:
        return solved[k]
    else:
        answer = _trib(k - 1, solved) + _trib(k - 2, solved) + _trib(k - 3, solved)

        solved[k] = answer

        return answer
